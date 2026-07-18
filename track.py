from dataclasses import dataclass


@dataclass
class Track:
    name: str
    points: list[tuple[float, float]]
    elevations: list[float | None]

    def toPointStr(self, elevation: bool = True) -> str:
        lines = []
        #lines.append(f"    <name>{self.name}</name>")
        lines.append("  <trk>")
        lines.append("    <trkseg>")

        for (lat, lon), ele in zip(self.points, self.elevations):
            if elevation and ele is not None:
                line = f'      <trkpt lat="{lat:.6f}" lon="{lon:.6f}"><ele>{ele:.6f}</ele></trkpt>'
            else:
                line = f'      <trkpt lat="{lat:.6f}" lon="{lon:.6f}"></trkpt>'
            lines.append(line)

        lines.append("    </trkseg>")
        lines.append("  </trk>")

        return "\n".join(lines)