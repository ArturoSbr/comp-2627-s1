# Assignment 03: Vibe Coding Your Own Web App

For your final assignment, you will build and ship your own interactive web app
from scratch and publish it live on the internet using **GitHub Pages**.

The goal of this assignment is to get you comfortable with **vibe coding** using
an agentic coding IDE. Instead of treating AI like a simple chat box (copying
and pasting code back and forth from `chatgpt.com` or `gemini.com`), you will
work alongside an AI agent that can plan, create files, run commands, fix bugs,
and help you deploy a real project.

This is an **individual** project, and the topic is completely open. Build
something useful, fun, or curious that you actually want to exist!

## Need Inspiration?

Think back to the demos we saw in class, like my
[Japanese Vocabulary App](https://minnacards.com) or the Gradient Descent
visualizer, or pick any idea of your own. A few starting points:

* **Economics & Stats Visualizers:** an interactive supply/demand or IS-LM
  simulator, a regression/OLS residual playground, a Central Limit Theorem
  simulator, or a compound interest / inflation explorer.
* **Study & Productivity Tools:** a spaced-repetition flashcard app for another
  class, a Pomodoro + task tracker, a GPA/grade calculator, or a reading list
  organizer.
* **Personal Utilities:** a budget/expense splitter, a workout or habit tracker,
  a meal planner, or a music/playlist explorer.
* **Interactive Experiences & Mini-Games:** a trivia quiz, a typing speed test,
  a puzzle game, or an interactive data story.

## Before You Start: Important Rules & Tips

* **Use an agentic coding IDE (not a web chatbot):** We used
  [Antigravity IDE](https://antigravity.google/product/antigravity-ide/) in
  class, and you are also welcome to experiment with **Cursor** or **Claude
  Code**. Whatever you choose, let the agent edit files and run commands inside
  your project rather than copy-pasting code from a browser chatbot.
* **Use skills to think before building:** Kick off your project with
  `/grill-me` (so the agent interviews you to clarify requirements and catch
  edge cases) and `/plan` (so you review a concrete plan before any code is
  written). If you use another tool, ask your agent to interview you and draft a
  plan first.
* **Tell your agent about GitHub Pages *up front*:** Before your agent writes a
  single line of code, tell it that the app **must be hosted on GitHub Pages**
  (a static web app, such as HTML/CSS/JavaScript or a static React/Vite build).
  GitHub Pages cannot run native mobile apps (like Flutter) or server-side
  backends (like Flask/FastAPI with a database), so stating this early avoids
  having to rebuild later.
* **Do NOT spend any money:** Build this entirely for free (`$0`) using tools
  you already have access to, including your student Google AI Pro plan and free
  GitHub Pages. Do not pay for APIs, paid hosting, custom domains, or paid IDE
  subscriptions.
* **Managing weekly limits (Antigravity tip):** If you notice you are running
  low on weekly quota, a great strategy is to **plan with Neon** (for
  `/grill-me`, `/plan`, and tricky design decisions) and **execute with
  Hydrogen** to write the code and make routine edits.

## What You Need for Full Credit

Before submitting, make sure you have all four items:

1. A **live, interactive web app** hosted on GitHub Pages that loads and works
   cleanly in the browser.
2. A **public GitHub repository** containing your app's code.
3. A **`README.md`** file in your project repository briefly explaining what
   your app does and how to use it.
4. A **clean Pull Request** into `develop` on
   [our course repo](https://github.com/ArturoSbr/comp-2627-s1) that adds your
   app's live link to `assignments/assignment-03/apps.md` and includes your
   **public GitHub repository URL** in the PR description.

---

## Step-by-Step Instructions

### Part 1: Create Your Own Repository & Build Your App

1. Go to [GitHub](https://github.com) and create a **new Public repository**
   for your project (click the `+` icon in the top right > **New repository**).
   * Give it a short, clean name (e.g., `ols-playground` or `study-cards`).
   * Make sure it is set to **Public** and check **Add a README file**.
   * Click **Create repository**.
2. Clone your new repository to your computer via SSH (somewhere outside
   `comp-2627-s1`, such as your `Documents` folder):
   ```bash
   git clone git@github.com:<your-username>/<your-repo-name>.git
   ```
3. Open your new repository folder in
   [Antigravity IDE](https://antigravity.google/product/antigravity-ide/) (or
   Cursor / Claude Code): `File > Open Folder` and select `<your-repo-name>`.
4. Start vibe coding!
   * Begin with `/grill-me` and `/plan`, describe what you want to build, and
     explicitly tell the agent that **the app will be hosted on GitHub Pages**
     and must cost nothing to build or run.
   * Review the plan, then let the agent build the app and run it locally so you
     can test it in your browser.
   * Iterate! Ask the agent to fix bugs, improve the layout, add features, and
     update `README.md` to explain what your app does and how to use it.
5. Once your app works locally, commit and push your code to your repository
   (you can run these commands yourself in the terminal or ask your agent to
   help):
   ```bash
   git add .
   git commit -m "Build initial version of my web app"
   git push
   ```

### Part 2: Deploy to GitHub Pages

6. Ask your agent to prepare your repository for **GitHub Pages** deployment.
   * If your app is plain HTML/CSS/JavaScript, make sure `index.html` is at the
     root (or in a `docs/` folder) and uses relative paths.
   * If your app uses a build tool (like Vite or React), ask your agent to
     configure the repository base path (`/<your-repo-name>/`) and add a GitHub
     Actions workflow to build and deploy to GitHub Pages automatically.
   * Commit and push any deployment changes to your repository.
7. Enable GitHub Pages in your repository on GitHub:
   * Open your project repository in your browser and click **Settings** >
     **Pages** (in the left sidebar).
   * Under **Build and deployment > Source**, select either **GitHub Actions**
     (if your agent added a deploy workflow) or **Deploy from a branch**
     (`main` / `/ (root)`).
   * Wait a minute or two for the deployment to finish. (If you used GitHub
     Actions, you can watch its progress in your repository's **Actions** tab.)
8. Open your live site at
   `https://<your-username>.github.io/<your-repo-name>/` and test it thoroughly!
   * *Tip:* If the page is blank or styles are missing, open your browser
     console or tell your agent what happened. Base-path issues on GitHub Pages
     are very common, and your agent can fix them quickly.

### Part 3: Submit Your App via Pull Request

9. Open the **course repo** in your code editor: go to `File > Open Folder` and
   select the folder named `comp-2627-s1`.
10. Open a new Terminal from `Terminal > New Terminal`.
11. Make sure you are on the `develop` branch and up to date:
    ```bash
    git switch develop
    git pull
    ```
12. Create and switch to your own branch using the **exact** pattern
    `assignment-03/<your student ID>`:
    ```bash
    git switch -c assignment-03/<your student ID>
    ```
    For example, if your student ID is `130524`, run:
    ```bash
    git switch -c assignment-03/130524
    ```
    *Be very careful with spelling!* Make sure your branch starts with
    `assignment-03/` followed by your student ID.
13. Open `assignments/assignment-03/apps.md` and add a new bullet at the bottom
    with a **short title** that describes your app and a **link to your live
    GitHub Pages site**:
    ```markdown
    * [Short Title Describing Your App](https://<your-username>.github.io/<your-repo-name>/)
    ```
    * Follow the exact format shown by the first entry in `apps.md`.
    * Do **not** add a paragraph or summary, just the bullet with a short
      descriptive title and hyperlink.
    * Do **not** edit or delete anyone else's entry.
14. Save your changes (`File > Save`), then stage, commit, and push your branch:
    * Stage only `apps.md`:
      ```bash
      git add assignments/assignment-03/apps.md
      ```
    * Commit with a clear message:
      ```bash
      git commit -m "Add 130524 app to assignment 03"
      ```
    * Push your branch to GitHub:
      ```bash
      git push
      ```
      *(The first time you push your branch, Git will yell at you that you
      haven't registered the upstream branch. Don't panic: just copy and paste
      the command it suggests and press Enter.)*
15. Open your Pull Request on GitHub:
    * Go to [our repo](https://github.com/ArturoSbr/comp-2627-s1) in your
      browser, find your branch, and click **Compare & pull request**.
    * Make sure you request to merge into **`develop`**. It should look like:
      `base: develop <- compare: assignment-03/130524`.
    * In the **PR description**, include the link to your **public GitHub
      repository** (e.g., `https://github.com/<your-username>/<your-repo-name>`).
    * Click **Create pull request**.

*Want to keep improving your app after submitting?* Go for it! Pushing new
commits to your own project repository will automatically update your live
GitHub Pages site, so there is no need to open another PR unless your app's URL
changes.
