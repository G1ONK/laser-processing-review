import {Workbook} from "@oai/artifact-tool";
const wb=Workbook.create();
console.log(wb.help("hyperlink",{include:"index,examples,notes",maxChars:2900}).ndjson)
