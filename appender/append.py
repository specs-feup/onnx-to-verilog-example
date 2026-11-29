import sys, shutil, yaml
cfg = yaml.safe_load(open(sys.argv[1]))
p = cfg["parameters"]
shutil.copy(f'{cfg["files_root"]}/{p["src"]}', "out.txt")

print(f"CAPI=2:\nname: {cfg['vlnv']}\n"
    "filesets: {out: {files: [out.txt], file_type: user}}\n"
    "targets: {default: {filesets: [out]}}\n")

open("out.txt", "a").write(p["line"] + "\n")
open("out.core", "w").write(f"CAPI=2:\nname: {cfg['vlnv']}\n"
    "filesets: {out: {files: [out.txt], file_type: user}}\n"
    "targets: {default: {filesets: [out]}}\n")
