export class Icon {
    constructor(templateId, svgUrl) {
        this.template = document.getElementById(templateId);
        this.svgUrl = svgUrl;
    }

    async load() {
        const svgText = await fetch(this.svgUrl).then(r => r.text());
        this.template.innerHTML = svgText;
    }

}
