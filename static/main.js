import { RiskBoard } from "./lib/RiskBoard.js";
import { Tooltip } from "./lib/Tooltip.js";
import { HoverController } from "./lib/HoverController.js";
import { TerritoriesController } from "./lib/TerritoriesController.js";
import { Icon } from "./lib/Icon.js";

async function init() {
    const board = new RiskBoard("board-wrapper", "/static/board.svg");
    const icon = new Icon("svg-icon-template", "/static/icon.svg");
    await board.load();
    await icon.load();

    // TODO : This makes the assumption that there is only one game in progress.
    const territories = new TerritoriesController("/game/get-territories");
    territories.paintTerritories(board);
    territories.paintIcons(board, icon);

    const tooltip = new Tooltip("tooltip");
    const hover = new HoverController(territories.getTerritoryIds(), tooltip);

    hover.attach();
}

init();
