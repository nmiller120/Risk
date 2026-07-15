export class HoverController {
    constructor(countryIds, tooltip) {
        this.countryIds = countryIds;
        this.tooltip = tooltip;
    }

    bringToFront(el) {
        // TODO: Make sure this isn't just creating a bunch of elements.
        el.parentNode.appendChild(el);
    }

    attach() {
        this.countryIds.forEach(id => {
            const center = document.getElementById(`${id}_center`);
            const country = document.getElementById(id);
            if (!center || !country) return;

            const originalFill =
                country.style.fill || country.getAttribute("fill") || "none";

            const originalStroke =
                country.style.stroke || country.getAttribute("stroke") || "none";

            const originalStrokeWidth =
                country.style.strokeWidth || country.getAttribute("stroke-width") || "none";

            center.addEventListener("mouseenter", e => {
                country.style.stroke = "yellow";
                country.style.strokeWidth = "5px";
                this.tooltip.show(id, e.pageX + 12, e.pageY + 12);
                this.bringToFront(country);
            });

            center.addEventListener("mousemove", e => {
                this.tooltip.show(id, e.pageX + 12, e.pageY + 12);
            });

            center.addEventListener("mouseleave", () => {
                // country.style.fill = originalFill;
                country.style.stroke = originalStroke;
                country.style.strokeWidth = originalStrokeWidth;
                this.tooltip.hide();
            });
        });
    }
}
