#!/usr/bin/env python3
import inkex
from inkex import PathElement
from inkex.paths import Path
from inkex.transforms import Transform


SVG_PX_TO_MM = 25.4 / 96.0
SVG_PX_TO_INCH = 1.0 / 96.0


class SvgPathExporter(inkex.EffectExtension):

    def add_arguments(self, pars):
        pars.add_argument("--format", default="openscad")
        pars.add_argument("--unit", default="svg")
        pars.add_argument("--origin", default="none")

    def effect(self):
        selection = [
            el for el in self.svg.selection.values()
            if isinstance(el, PathElement)
        ]

        if not selection:
            inkex.errormsg("Bitte einen Pfad auswählen.")
            return

        path = selection[0]
        points = self.extract_points(path)

        points = self.apply_unit_scaling(points)
        points = self.apply_origin(points)

        output = self.format_output(points)
        inkex.utils.debug(output)

    # -------------------------------------------------

    def extract_points(self, path_el):
        path = Path(path_el.path).to_absolute()
        transform = path_el.composed_transform()

        points = []

        for pt in path.end_points:
            p = transform.apply_to_point((pt.x, pt.y))
            points.append([p.x, p.y])

        return points


    # -------------------------------------------------

    def apply_unit_scaling(self, points):
        if self.options.unit == "mm":
            factor = SVG_PX_TO_MM
        elif self.options.unit == "inch":
            factor = SVG_PX_TO_INCH
        else:
            return points

        return [[x * factor, y * factor] for x, y in points]

    # -------------------------------------------------

    def apply_origin(self, points):
        if self.options.origin == "none":
            return points

        xs = [p[0] for p in points]
        ys = [p[1] for p in points]

        if self.options.origin == "bottom_left":
            ox, oy = min(xs), min(ys)
        elif self.options.origin == "center":
            ox = (min(xs) + max(xs)) / 2
            oy = (min(ys) + max(ys)) / 2
        else:
            return points

        return [[x - ox, y - oy] for x, y in points]

    # -------------------------------------------------

    def format_output(self, points):
        if self.options.format == "openscad":
            return self.format_openscad(points)
        elif self.options.format == "c_array":
            return self.format_c(points)
        elif self.options.format == "python_array":
            return self.format_python(points)
        else:
            return "Unbekanntes Format"

    # -------------------------------------------------

    def format_openscad(self, points):
        lines = ["polygon(points = ["]
        for x, y in points:
            lines.append(f"    [ {x:.6f}, {y:.6f} ],")
        lines.append("]);")
        return "\n".join(lines)

    def format_c(self, points):
        lines = ["float polygon[][2] = {"]
        for x, y in points:
            lines.append(f"    {{ {x:.6f}f, {y:.6f}f }},")
        lines.append("};")
        return "\n".join(lines)

    def format_python(self, points):
        lines = ["polygon = ["]
        for x, y in points:
            lines.append(f"    ({x:.6f}, {y:.6f}),")
        lines.append("]")
        return "\n".join(lines)


if __name__ == "__main__":
    SvgPathExporter().run()

