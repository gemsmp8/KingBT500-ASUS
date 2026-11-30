#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Fetch Realtek firmware without redistributing it; verify published hashes."""
import hashlib, sys, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
RES=ROOT/"Resources"
FILES={"rtl8761bu_fw.bin":("1d7a9597349ad89344fa16c1913d3e39e9a12e966e417ca16871bc79bbe59edb",44484),"rtl8761bu_config.bin":("6c28a3f07c6a30ed208c4b64862a23f02b7d93543ea980edd24df16bab45095f",6)}
BASES=("https://kernel.googlesource.com/pub/scm/linux/kernel/git/firmware/linux-firmware/+/refs/tags/20260221/rtl_bt/","https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/plain/rtl_bt/")
def main():
 RES.mkdir(exist_ok=True); data={}
 for name,(expected,size) in FILES.items():
  p=RES/name
  if p.exists(): raw=p.read_bytes()
  else:
   errors=[]
   for base in BASES:
    try:
     url=base+name
     if "googlesource.com" in base: url += "?format=TEXT"
     req=urllib.request.Request(url,headers={"User-Agent":"KingBT500-ASUS"})
     with urllib.request.urlopen(req,timeout=60) as response: raw=response.read()
     if "googlesource.com" in base:
      import base64
      raw=base64.b64decode(raw)
     break
    except Exception as e: errors.append(str(e))
   else: sys.exit(f"Could not download {name}: {'; '.join(errors)}")
  digest=hashlib.sha256(raw).hexdigest()
  if len(raw)!=size or digest!=expected: sys.exit(f"Integrity failure {name}: {len(raw)} bytes {digest}")
  p.write_bytes(raw); data[name]=raw; print(f"Verified {name} sha256={digest}")
 fw,cfg=data["rtl8761bu_fw.bin"],data["rtl8761bu_config.bin"]
 if fw[:8]!=b"Realtech" or cfg[:4]!=bytes([0x55,0xAB,0x23,0x87]): sys.exit("Firmware signature invalid")
 def arr(sym,b):
  rows=[", ".join(f"0x{x:02X}" for x in b[i:i+16]) for i in range(0,len(b),16)]
  return f"static const uint8_t {sym}[] = {{\n"+"\n".join("    "+r+"," for r in rows)+f"\n}};\nstatic const uint32_t {sym}Len = {len(b)};\n"
 (ROOT/"RTLFirmwareData.hpp").write_text("#pragma once\n"+arr("kRtl8761buFw",fw)+"\n"+arr("kRtl8761buConfig",cfg))
if __name__=="__main__": main()
