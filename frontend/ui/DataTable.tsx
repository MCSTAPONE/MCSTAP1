"use client";
import { useRef, useState, useEffect, type ComponentProps } from "react";
import { Search } from "lucide-react";

export default function DataTable({
  searchable = true,
  ...props
}: ComponentProps<"table"> & { searchable?: boolean }) {
  const table = useRef<HTMLTableElement>(null);
  const [query, setQuery] = useState("");
  const [count, setCount] = useState<number | null>(null);
  useEffect(() => {
    if (!searchable || !table.current) return;
    const rows = Array.from(table.current.tBodies).flatMap((body) =>
      Array.from(body.rows),
    );
    let visible = 0;
    for (const row of rows) {
      if (row.querySelector("th") || row.cells.length === 1) continue;
      row.hidden = !Array.from(row.cells).some((cell) =>
        cell.textContent?.toLowerCase().includes(query.toLowerCase().trim()),
      );
      if (!row.hidden) visible++;
    }
    setCount(visible);
  }, [query, searchable, props.children]);
  return (
    <div className="table-shell">
      {searchable && (
        <div className="table-tools">
          <label>
            <Search />
            <input
              aria-label="Filter table"
              placeholder="Filter rows"
              type="search"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
          </label>
          <span aria-live="polite">
            {count !== null && count + " " + (count === 1 ? "row" : "rows")}
          </span>
        </div>
      )}
      <div className="table-scroll">
        <table ref={table} {...props} />
      </div>
      {query && count === 0 && <p className="empty-cell">No matching rows</p>}
    </div>
  );
}
