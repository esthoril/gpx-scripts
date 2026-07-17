from pathlib import Path

header = """
<?xml version="1.0" encoding="UTF-8"?>
<gpx version="1.1" creator="GPS Track Editor" xmlns="http://www.topografix.com/GPX/1/1" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:gte="http://www.gpstrackeditor.com/xmlschemas/General/1" xmlns:gpxtpx="http://www.garmin.com/xmlschemas/TrackPointExtension/v1" xmlns:gpxx="http://www.garmin.com/xmlschemas/GpxExtensions/v3" targetNamespace="http://www.topografix.com/GPX/1/1" elementFormDefault="qualified" xsi:schemaLocation="http://www.topografix.com/GPX/1/1 http://www.topografix.com/GPX/1/1/gpx.xsd">
<metadata>
	<name>Via Alpina Yellow</name>
</metadata>
"""

def split(input):
    with open(input, 'r') as f, open("output.gpx", 'w') as g:
        for line in f:
            line = line.replace("/><trkpt", "/>\n    <trkpt")
            g.write(line)
        


def clean(input):
    res = ""
    with open(input, 'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith("<trkpt"):
                res += f"    {line}</trkpt>\n"
    return res
                
def via_alpina():
    root = Path("F:/Hiking/2026 Via Alpina Yellow/gpx")
    input = root / "B01.gpx"

    with open("output.gpx", 'a') as g:
        g.write(header)
        g.write("<trk>\n")
        g.write("  <name>Via Alpina Yellow</name>\n")
        g.write("  <trkseg>\n")
   
        for i in range(1, 41):
            num = f"{i}".zfill(2)
            input = root / f"B{num}.gpx"
            res = clean(input)
            g.write(res)
            
        g.write("  </trkseg>\n")
        g.write("</trk>\n")
        g.write("</gpx>")

                
if __name__ == "__main__":
    input = Path("F:/Hiking/2026 Via Alpina Yellow/") / "via-alpina-yellow.gpx"
    split(input)