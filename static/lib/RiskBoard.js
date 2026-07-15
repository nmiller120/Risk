export class RiskBoard {
    constructor(wrapperId, svgUrl) {
        this.wrapper = document.getElementById(wrapperId);
        this.svgUrl = svgUrl;
    }

    async load() {
        const svgText = await fetch(this.svgUrl).then(r => r.text());
        this.wrapper.innerHTML = svgText;
    }

    getTerritoryElement(id) {
        return document.getElementById(id);
    }

    getCenter(id) {
        return document.getElementById(`${id}_center`);
    }
}
