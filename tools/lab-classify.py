#!/usr/bin/env python3
"""Classify Wine/lab logs by failure signature. Usage: lab-classify.py [--json] FILE...
Signatures adapted from malagic99/fable GameDoctor.swift (MIT) + local additions.
Each rule: id, class, needles (any, lowercase), vetoes (none may appear)."""
import sys, json, re
R = [
 ("vcredist","deps",["msvcp140","vcruntime140","msvcr120","msvcr100","vcomp140"],[]),
 ("dotnet-fw","deps",["mscoree","clr.dll","mscorlib"],[]),
 ("dwrite-c0000135","wine",["c0000135"],[]),
 ("anticheat","blocker",["easyanticheat","battleye","beservice","vgc.exe","vanguard"],[]),
 ("d3d12-device","gfx",["failed to create d3d12","d3d12createdevice failed","device removed"],[]),
 ("d3d11-device","gfx",["failed to create d3d11","d3d11createdevice failed","d3d11: failed to create device"],[]),
 ("int3-cpu-gate","protector",["illegal instruction","exception_breakpoint","0x80000003"],[]),
 ("missing-dll","deps",["err:module:import_dll","dll not found"],[]),
 ("legacy-directx","deps",["d3dx9_","d3dx11_","x3daudio"],[]),
 ("d3dmetal-dlopen","gfx",["failed to dlopen d3dmetal","gfxthandle"],[]),
 ("dll-init-c0000142","wine",["c0000142"],[]),
 ("quarantine","macos",["library load disallowed by system policy","code signature invalid","no cdhash"],[]),
 ("freetype","wine",["wine cannot find the freetype font library"],[]),
 ("gnutls","wine",["failed to load libgnutls","gnutls_initialize failed"],[]),
 ("steam-service","steam",["failed to create service pipe","bopenservice failed","failed to load steam service"],[]),
 ("gpu-hang","gfx",["execution of the command buffer was aborted","iogpucommandqueue","gpu restart","kiogpucommandbuffercallbackerror"],[]),
 ("oom","mem",["e_outofmemory","0x8007000e","not enough memory resources"],[]),
 ("denuvo","blocker",["denuvo"],[]),
 ("xaudio","deps",["xaudio2_","xactengine"],[]),
 ("wineserver-mismatch","wine",["your wineserver binary was not upgraded correctly","wine client error:0: version mismatch"],[]),
 ("dotnet-modern-missing","deps",["failed to resolve hostfxr.dll","you must install .net to run this application"],[]),
 ("coreclr-host","wine",["failed to create coreclr","failed to load system.private.corelib"],[]),
 ("avalonia-no-surface","blocker",["unable to initialize winui compositor","createdispatcherqueuecontroller"],[]),
 ("mono-ipc-singleinstance","blocker",["ipcserverchannel","must have a structlayout attribute"],[]),
 ("wpf-culture-4096","wine",["culturenotfoundexception","4096 (0x1000) is an invalid culture"],[]),
 ("engine-gfx-init","gfx",["initializeenginegraphics failed","failed to initialize player","failed to initialize graphics"],[]),
 ("physx","deps",["physxloader","physx3"],[]),
 ("ue-d3d12rhi","gfx",["dynamic rhi module `d3d12rhi`","failed to choose a valid graphics adapter"],[]),
 # local additions: Wine-side faults that precede a stuck protector splash
 ("rsp0-exception-loop","protector",["rsp=0000000000000000","rsp=0x0 "],[]),
 ("unimplemented-func","wine",["unimplemented function"],[]),
 ("vaalloc-fail","mem",["err:virtual:allocate_virtual_memory out of memory"],[]),
 ("vk-surface-missing","gfx",["vk_khr_win32_surface","no win32 surface"],[]),
]
# DLL-name rules only count when the name sits on a load-failure line (not WINEDLLOVERRIDES etc.)
LOADFAIL = ("err:module","c0000135","could not load","failed to load","cannot find","not found")
CTX = {"vcredist"}
def _hit(i, n, t):
    if i not in CTX: return any(x in t for x in n)
    return any(x in l and any(f in l for f in LOADFAIL) for l in t.splitlines() for x in n)
def classify(text):
    # "regsvr32: Successfully registered DLL 'XAudio2_N.dll'" is benign setup output, not failure evidence
    t = "\n".join(l for l in text.lower().splitlines() if "successfully registered dll" not in l)
    return [(i,c) for i,c,n,v in R if _hit(i,n,t) and not any(x in t for x in v)]
if __name__ == "__main__":
    a = sys.argv[1:]; js = "--json" in a; a = [x for x in a if x != "--json"]
    out = {}
    for f in a:
        try: out[f] = [i for i,_ in classify(open(f, errors="ignore").read()[-4_000_000:])]
        except OSError as e: out[f] = ["ERR:"+str(e)]
    if js: print(json.dumps(out, indent=1))
    else:
        for f,v in out.items(): print(f"{f}: {', '.join(v) or '-'}")
