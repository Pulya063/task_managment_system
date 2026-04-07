import { test, expect } from "@playwright/test";

test.describe("Task Management smoke", () => {
  test("login, create task, assign task, mark complete, delete task", async ({ page }) => {
    await page.goto("http://127.0.0.1:5173/login");

    await page.getByLabel("Email").fill("alice.qa@example.com");
    await page.getByLabel("Password").fill("Password123");
    await page.getByRole("button", { name: "Sign in" }).click();

    await expect(page.getByRole("heading", { name: "Alice QA" })).toBeVisible();

    await page.getByLabel("Title").fill("Playwright smoke task");
    await page.getByLabel("Description").fill("Created by smoke automation.");
    await page.getByLabel("Assign to").selectOption({ label: "Mark Dev" });
    await page.getByRole("button", { name: "Create task" }).click();

    await expect(page.getByText("Task created successfully.")).toBeVisible();
    await expect(page.getByText("Playwright smoke task")).toBeVisible();

    const row = page.getByRole("row").filter({ hasText: "Playwright smoke task" });
    await row.getByRole("button", { name: "Edit" }).click();
    await page.getByLabel("Status").selectOption("completed");
    await page.getByRole("button", { name: "Update task" }).click();

    await expect(page.getByText("Task updated successfully.")).toBeVisible();
    await row.getByRole("button", { name: "Delete" }).click();
    await expect(page.getByText("Task deleted successfully.")).toBeVisible();
  });
});
