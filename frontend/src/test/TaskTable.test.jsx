import { describe, expect, test, vi } from "vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import TaskTable from "../components/TaskTable";

describe("TaskTable", () => {
  test("shows the empty message when there is nothing yet", () => {
    render(<TaskTable tasks={[]} onEdit={() => {}} onDelete={() => {}} />);

    expect(screen.getByText("No tasks yet")).toBeInTheDocument();
    expect(screen.getByText(/Create one from the form/i)).toBeInTheDocument();
  });

  test("shows task stuff and calls the buttons", () => {
    const edit_click = vi.fn();
    const delete_click = vi.fn();
    const item = {
      id: 7,
      title: "Regression task",
      description: "Check rendering",
      priority: "high",
      status: "in_progress",
      owner: { full_name: "Alice QA" },
      assignee: { full_name: "Mark Dev" }
    };

    render(<TaskTable tasks={[item]} onEdit={edit_click} onDelete={delete_click} />);

    expect(screen.getByText("Regression task")).toBeInTheDocument();
    expect(screen.getByText("Mark Dev")).toBeInTheDocument();
    expect(screen.getByText("Alice QA")).toBeInTheDocument();

    // just making sure the buttons really call back out
    fireEvent.click(screen.getByRole("button", { name: "Edit" }));
    fireEvent.click(screen.getByRole("button", { name: "Delete" }));

    expect(edit_click).toHaveBeenCalledWith(item);
    expect(delete_click).toHaveBeenCalledWith(7);
  });
});
