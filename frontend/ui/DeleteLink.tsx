import { useRef, type ReactNode } from "react";
import { Trash2 } from "lucide-react";

export default function DeleteLink({
  href,
  children,
  className = "delete-btn",
  title,
}: {
  href: string;
  children: ReactNode;
  className?: string;
  title?: string;
}) {
  const dialog = useRef<HTMLDialogElement>(null);
  return (
    <>
      <button
        type="button"
        title={title}
        aria-label={title || "Delete"}
        className={className}
        onClick={() => dialog.current?.showModal()}
      >
        {children}
      </button>
      <dialog
        ref={dialog}
        className="confirmation"
        aria-label="Confirm deletion"
      >
        <Trash2 />
        <h3>Delete this item?</h3>
        <p>This action cannot be undone.</p>
        <div>
          <button
            type="button"
            className="btn-secondary"
            onClick={() => dialog.current?.close()}
          >
            Cancel
          </button>
          <button
            type="button"
            className="btn-danger"
            onClick={() => location.assign(href)}
          >
            Delete
          </button>
        </div>
      </dialog>
    </>
  );
}
