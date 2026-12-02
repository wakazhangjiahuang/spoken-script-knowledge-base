"""Read a private Zhiyan task package and package native Skill results."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

REQUEST = "zhiyan-spoken-request/2"
RESULT = "zhiyan-spoken-result/2"
ADAPTERS = {"commercial-illustration", "ai-video", "ai-product-development", "longshouqiao_starry_hot_spring"}
ID = re.compile(r"[A-Za-z0-9_-]{1,120}")
SOURCE = re.compile(r"(?:originals|knowledge)/[A-Za-z0-9_-]+\.[a-z0-9]+")
MAX = 96 * 1024**2


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2)+"\n").encode()


def read_request(path):
    with ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or sum(x.file_size for x in archive.infolist()) > MAX + 8 * 1024**2:
            raise ValueError("Duplicate or oversized archive entries.")
        for name in ("manifest.json", "request.txt"):
            if archive.getinfo(name).file_size > 4 * 1024**2:
                raise ValueError("Oversized task header.")
        manifest = json.loads(archive.read("manifest.json"))
        if (manifest["format"] not in {REQUEST, "zhiyan-spoken-request/1"} or
                not all(ID.fullmatch(manifest[k]) for k in ("id", "workflow"))):
            raise ValueError("Invalid task package identity.")
        if manifest["format"] == REQUEST and manifest["adapter"] not in ADAPTERS:
            raise ValueError("Invalid source adapter.")
        entries = manifest["attachments"] + manifest.get("selectedKnowledge", [])
        files = {}
        for entry in entries:
            name = entry["path"]
            if not SOURCE.fullmatch(name) or name in files or archive.getinfo(name).file_size > 20 * 1024**2:
                raise ValueError("Invalid source entry.")
            data = archive.read(name)
            if digest(data) != entry["sha256"] or len(data) != entry.get("size", len(data)):
                raise ValueError(f"Source checksum mismatch: {name}")
            files[name] = data
        if set(names) != {"manifest.json", "request.txt", *files}:
            raise ValueError("Unexpected archive entries.")
        return manifest, archive.read("request.txt"), files


def unpack(path, destination):
    manifest, request, files = read_request(path)
    destination.mkdir(parents=True, exist_ok=False)
    for name, data in {"manifest.json": json_bytes(manifest), "request.txt": request, **files}.items():
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def load(path):
    return json.loads(path.read_bytes())


def pack(path, run, output, stage, deliverables):
    manifest, request, files = read_request(path)
    receipt = load(run/"event-001.json")
    original_inventory = run/"source-manifest.json"
    if receipt["files"]["source-manifest.json"] != digest(original_inventory.read_bytes()):
        raise ValueError("Original intake manifest changed.")
    inventory = load(original_inventory)["sources"]
    if not inventory or inventory[0]["sha256"] != digest(request):
        raise ValueError("Result does not match the original task request.")
    expected = sorted(digest(b) for b in files.values())
    if sorted(x["sha256"] for x in inventory[1:]) != expected:
        raise ValueError("Result sources differ from the originating task.")
    for item in inventory:
        source = (run/item["stored_path"]).resolve()
        if not source.is_relative_to(run.resolve()) or digest(source.read_bytes()) != item["sha256"]:
            raise ValueError("An intake source changed on disk.")
    snapshot = run/"v3-run-context.json"
    if receipt["files"].get(snapshot.name) != digest(snapshot.read_bytes()):
        raise ValueError("Run context no longer matches the intake.")
    context = load(snapshot)
    if manifest.get("adapter") and context["route"]["primary_adapter_id"] != manifest["adapter"]:
        raise ValueError("Result route disagrees with the task adapter.")
    if stage == "A":
        if receipt["task_mode"] != "A" or not deliverables or not (run/"a-proposal.json").is_file():
            raise ValueError("Complete native A proposal before packaging.")
        proposal = load(run/"a-proposal.json")
        if proposal.get("source_hashes") != [i["sha256"] for i in inventory] or proposal.get("run_context") != context:
            raise ValueError("A proposal does not match intake materials.")
        deliverables = [run/"a-proposal.json", *deliverables]
        status = "PENDING_USER_CONFIRMATION"
    else:
        if receipt["task_mode"] != "B" or not deliverables:
            raise ValueError("Complete native B production before packaging.")
        handoff = run/"a-handoff.json"
        if receipt["files"].get(handoff.name) != digest(handoff.read_bytes()):
            raise ValueError("B is missing its confirmed handoff.")
        for p in deliverables:
            receipt = load(p.with_suffix(".delivery.json"))
            if (p.suffix.lower() != ".xlsx" or receipt["file_name"] != p.name or
                    receipt["sha256"] != digest(p.read_bytes()) or receipt["readback_status"] != "PASS"):
                raise ValueError("B workbooks must match their native export receipt.")
        status = "DRAFT_EXPORTED"
    allowed = {".md", ".txt", ".json"} if stage == "A" else {".md", ".txt", ".xlsx", ".json", ".zip"}
    for p in deliverables:
        if p.suffix.lower() not in allowed or not SOURCE.fullmatch(f"originals/{p.name}"):
            raise ValueError("Use an ASCII output filename and supported extension.")
    files_out = {f"originals/result-{p.name}":p.read_bytes() for p in deliverables}
    if len(files_out) != len(deliverables):
        raise ValueError("Result attachment names must be unique.")
    files_out.update({k:v for k,v in files.items() if k.startswith("originals/")})
    if sum(len(v) for v in files_out.values()) > MAX or any(len(v)>20*1024**2 for v in files_out.values()):
        raise ValueError("Result exceeds attachment size limits.")
    references = [
        {"id": f"f-{i}", "path": k, "name": k.split("/", 1)[1], "type": "application/octet-stream",
         "sha256": digest(v), "size": len(v)} for i,(k,v) in enumerate(files_out.items(),1)
    ]
    result_id = "result-"+digest(json_bytes([manifest["id"], stage, references]))[:30]
    entry = {
        "format": RESULT, "id": result_id, "workflow": manifest["workflow"], "taskId": manifest["id"],
        "taskName": manifest["task"]["name"], "adapter": context["route"]["primary_adapter_id"],
        "stage": stage, "reviewStatus": status, "knowledgeRevision": context["knowledge"].get("version", ""),
        "attachments": references, "rows": manifest["rows"]
    }
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        archive.writestr("manifest.json", json_bytes(entry))
        for name, data in files_out.items():
            archive.writestr(name, data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    read = commands.add_parser("unpack")
    read.add_argument("request", type=Path)
    read.add_argument("destination", type=Path)
    result = commands.add_parser("pack")
    result.add_argument("request", type=Path)
    result.add_argument("run", type=Path)
    result.add_argument("stage", choices=["A", "B"])
    result.add_argument("output", type=Path)
    result.add_argument("deliverables", type=Path, nargs="+")
    args = parser.parse_args()
    if args.command == "unpack":
        unpack(args.request, args.destination)
    else:
        pack(args.request, args.run, args.output, args.stage, args.deliverables)


if __name__ == "__main__":
    main()
