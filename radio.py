import subprocess

url = "https://stream.revma.ihrhls.com/zc1957/hls.m3u8"
print(f"stream URL",url)
subprocess.run([
    "ffplay",
    "-nodisp",
    "-loglevel", "warning",
    url
])