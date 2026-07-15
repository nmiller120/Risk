export class Tooltip {
    constructor(id) {
        this.el = document.getElementById(id);
    }

    show(text, x, y) {
        this.el.innerText = text;
        this.el.style.left = `${x}px`;
        this.el.style.top = `${y}px`;
        this.el.style.opacity = "1";
    }

    hide() {
        this.el.style.opacity = "0";
    }
}
