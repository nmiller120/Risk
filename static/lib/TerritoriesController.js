/* ================================
   Constants
================================ */

const TERRITORY_IDS = [
    // North America
    "alaska",
    "northwest_territory",
    "greenland",
    "alberta",
    "ontario",
    "quebec",
    "western_united_states",
    "eastern_united_states",
    "central_america",

    // South America
    "venezuela",
    "brazil",
    "peru",
    "argentina",

    // Europe
    "iceland",
    "great_britain",
    "scandinavia",
    "northern_europe",
    "western_europe",
    "southern_europe",
    "ukraine",

    // Africa
    "north_africa",
    "egypt",
    "east_africa",
    "congo",
    "south_africa",
    "madagascar",

    // Asia
    "ural",
    "siberia",
    "yakursk",
    "kamchatka",
    "irkutsk",
    "mongolia",
    "japan",
    "afghanistan",
    "china",
    "middle_east",
    "india",
    "siam",

    // Australia
    "indonesia",
    "new_guinea",
    "western_australia",
    "eastern_australia"
];


export class TerritoriesController {

    constructor(territoriesUrl) {
        this.territoriesUrl = territoriesUrl;

        // TODO: this will need to come from the API eventually.
        this.territoryIds = TERRITORY_IDS;
    }

    async paintTerritories(riskBoard) {
        const response = await fetch(this.territoriesUrl);
        const territories = await response.json();
        console.log(territories);
        for (let i = 0; i < territories.length; i++) {
            console.log(territories[i]);
            var elem = riskBoard.getTerritoryElement(territories[i].name);
            console.log(elem);
            console.log(territories[i].player);
            var player = territories[i].player;

            // TODO rework this mapping.
            if (player == "red") {
                elem.style.fill = "#f18573";
            }
            else if (player == "blue") {
                elem.style.fill = "#78f9ff";
            }
            else if (player == "green") {
                elem.style.fill = "#a2ffba";
            }
            else {
                elem.style.fill = "";
            }


        }
    }

    async paintIcons(riskBoard, icon) {

        const ns = "http://www.w3.org/2000/svg";
        const mainSvg = document.getElementById("svg2");

        for (let i = 0; i < territories.length; i++) {

            const svgIcon = await loadSvg("/static/icon.svg");

            const g = document.createElementNS(ns, "g");

            const x = riskBoard.getCenter(territories[i].name).cx;
            const y = riskBoard.getCenter(territories[i].name).cy;

            g.setAttribute("transform", `translate(${x}, ${y})`);

            const importedIcon = document.importNode(svgIcon, true);

            g.appendChild(importedIcon);

            mainSvg.appendChild(g);
        }


    }

    getTerritoryElement(id) {
        return document.getElementById(id);
    }

    getTerritoryIds() {
        return this.territoryIds;
    }
}