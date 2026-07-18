from pathlib import Path
import xml.etree.ElementTree as ET

from track import Track


def read_gpx(filename: str | Path) -> list[Track]:
    tree = ET.parse(filename)
    root = tree.getroot()

    # GPX uses an XML namespace
    ns = {"gpx": root.tag.split("}")[0].strip("{")}

    tracks = []

    for trk in root.findall("gpx:trk", ns):
        points = []
        elevations = []

        # Combine all segments into one track
        for seg in trk.findall("gpx:trkseg", ns):
            for pt in seg.findall("gpx:trkpt", ns):
                lat = float(pt.attrib["lat"])
                lon = float(pt.attrib["lon"])
                points.append((lat, lon))

                ele = pt.find("gpx:ele", ns)
                elevations.append(float(ele.text) if ele is not None else None)

        tracks.append(Track(filename, points, elevations))

    return tracks


def cleanup_gpx(filepath: str | Path):
    tracks = read_gpx(filepath)

    for i, track in enumerate(tracks):
        print(f"Track {i+1}")
        print(f"  Points: {len(track.points)}")
        print(f"  First point: {track.points[0]}")
        print(f"  First elevation: {track.elevations[0]}")


def reduce_gpx_points(input_file, output_file, interval=2):
    tree = ET.parse(input_file)
    root = tree.getroot()

    # Handle GPX namespace
    ns = {'gpx': root.tag.split('}')[0].strip('{')}

    for trkseg in root.findall(".//gpx:trkseg", ns):
        trkpts = trkseg.findall("gpx:trkpt", ns)

        if len(trkpts) <= 2:
            # Nothing to reduce
            continue

        keep = [trkpts[0]]

        # Keep every interval-th point from the middle
        for i in range(1, len(trkpts) - 1):
            if (i - 1) % interval == 0:
                keep.append(trkpts[i])

        # Always keep last point
        if keep[-1] is not trkpts[-1]:
            keep.append(trkpts[-1])

        # Remove all existing points
        for pt in trkpts:
            trkseg.remove(pt)

        # Add back only the kept points
        for pt in keep:
            trkseg.append(pt)

    ET.register_namespace("", "http://www.topografix.com/GPX/1/1")
    tree.write(output_file, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    root = Path("F:/Hiking/2026 Via Alpina Yellow/_my_gpx")
    filepath = root / "vay_full.gpx"
    #cleanup_gpx(filepath)
    reduce_gpx_points(filepath, "output.gpx", interval=6)
