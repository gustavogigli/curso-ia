import asyncio, os, subprocess, sys, glob, edge_tts
os.environ["SSL_CERT_FILE"]="/root/.ccr/ca-bundle.crt"
PROXY="http://127.0.0.1:38687"; VOZ="pt-BR-AntonioNeural"
R="/home/user/audio/roteiros"; M="/home/user/audio/mp3"; T="/tmp/partes"
os.makedirs(T,exist_ok=True)
sem=asyncio.Semaphore(int(sys.argv[1]) if len(sys.argv)>1 else 6)
async def parte(txt,out):
    for t in range(6):
        async with sem:
            try:
                await asyncio.wait_for(edge_tts.Communicate(txt,VOZ,proxy=PROXY).save(out),timeout=90)
                if os.path.getsize(out)>1000: return
            except Exception as e: pass
        await asyncio.sleep(5*(t+1))
    raise RuntimeError("parte falhou "+out)
async def cap(f):
    n=os.path.basename(f)[:-4]; out=f"{M}/{n}.mp3"
    if os.path.exists(out): return
    paras=[p.strip() for p in open(f,encoding="utf-8").read().split("\n") if p.strip()]
    partes=[]
    for i,p in enumerate(paras):
        partes.append((p,f"{T}/{n}-{i:02d}.mp3"))
    try:
        await asyncio.gather(*(parte(p,o) for p,o in partes))
    except Exception as e:
        print("FALHOU",n,e,flush=True); return
    lst=f"{T}/{n}.txt"; open(lst,"w").write("".join(f"file '{o}'\n" for _,o in partes))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-ac","1","-ar","24000","-b:a","32k","-metadata",f"title=Aula {n[4:]}","-metadata","artist=Curso de IA",out+".tmp.mp3"],check=True)
    os.rename(out+".tmp.mp3",out)
    for _,o in partes: os.remove(o)
    print("ok",n,flush=True)
async def main():
    fs=sorted(glob.glob(R+"/cap-*.txt"))
    await asyncio.gather(*(cap(f) for f in fs))
asyncio.run(main())
