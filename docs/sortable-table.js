// Click a column header button to sort a table.sortable by that column; click again to reverse.
// A cell's data-value, when present, is what gets compared, so "1,234" sorts as a number.
document.querySelectorAll("table.sortable").forEach((table) => {
  const body = table.tBodies[0];
  const cellValue = (row, column) => {
    const cell = row.cells[column];
    return cell.dataset.value ?? cell.textContent.trim();
  };
  table.querySelectorAll("th button[data-column]").forEach((button) => {
    button.addEventListener("click", () => {
      const column = Number(button.dataset.column);
      const header = button.closest("th");
      const current = header.getAttribute("aria-sort");
      const direction = current
        ? (current === "ascending" ? "descending" : "ascending")
        : (button.dataset.first ?? "ascending");
      table.querySelectorAll("th[aria-sort]").forEach((other) => other.removeAttribute("aria-sort"));
      header.setAttribute("aria-sort", direction);
      const rows = [...body.rows].sort((first, second) => {
        const a = cellValue(first, column);
        const b = cellValue(second, column);
        const order = isNaN(a) || isNaN(b) ? a.localeCompare(b) : Number(a) - Number(b);
        return direction === "ascending" ? order : -order;
      });
      body.append(...rows);
    });
  });
});
