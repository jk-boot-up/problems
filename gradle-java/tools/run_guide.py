"""The step-by-step guides on how to run the projects: HOW_TO_RUN.md, .html and .pdf in every project and in the main folder."""
import re
import textwrap

REPOSITORY = "https://github.com/jk-boot-up/problems.git"
# This solution is slow on purpose: it shows what the better approach saves.
SLOW = {"1648-sell-diminishing-valued-colored-balls/v1-sell-one-ball-at-a-time"}


def requirements(java, gradle):
    return [
        ("p", f"You need a JDK, version 17 or newer, to start Gradle. Gradle {gradle} itself, JDK {java} and JUnit are downloaded automatically "
              "if they are missing, so the first run needs an internet connection and takes longer."),
        ("list", [
            "**macOS:** `brew install --cask temurin` (needs Homebrew), or the installer from [adoptium.net](https://adoptium.net)",
            "**Ubuntu / Debian:** `sudo apt install openjdk-21-jdk`",
            "**Windows:** the installer from [adoptium.net](https://adoptium.net)",
        ]),
        ("p", "Check that it is available:"),
        ("sh", "java -version"),
    ]


def windows():
    return ("p", "**On Windows**, write `.\\gradlew.bat` instead of `./gradlew` in all commands.")


def problems():
    return [
        ("list", [
            "**`JAVA_HOME is not set` or `java: command not found`:** install a JDK as in step 1 and open a new terminal.",
            "**Gradle says that it needs a newer JVM:** the installed Java is older than 17. Install a newer one.",
            "**`./gradlew: No such file or directory`:** the terminal is in the wrong folder. Go back to step 2.",
            "**`Permission denied`:** run `chmod +x gradlew` once.",
            "**A download fails, for example with `429 Too Many Requests`:** wait a minute and run the command again.",
            "**A test says `FAILED`:** the lines below it show the reason. The report in `build/reports/tests/test/index.html` has the details.",
        ]),
    ]


def test_lines(test_class, source):
    """What Gradle prints for each test. A parameterized test prints one line for each input."""
    lines = []
    for m in re.finditer(r"@(Test|ParameterizedTest)\b(.*?)\bvoid (\w+)\(([^)]*)\)", source, re.S):
        types = ", ".join(re.sub(r"\s+\w+$", "", a.strip()) for a in m[4].split(",")) if m[4].strip() else ""
        lines.append(f"{test_class} > {m[3]}({types})" + (" > [1] ..." if m[1] == "ParameterizedTest" else "") + " PASSED")
    return lines


def first_test(source):
    """The first plain test of a class, if it is short enough to serve as an example."""
    m = re.search(r"^( *)@Test\n(?:.*?)^\1\}$", source, re.M | re.S)
    return textwrap.dedent(m[0]) if m and m[0].count("\n") < 16 else None


def variant_guide(p, v, problem_dir, package_path, tests, java, gradle):
    """tests: name of each test class -> its source; the last one tests the solution."""
    main = f"{p['cls']}Test"
    lines = [line for name, source in tests.items() for line in test_lines(name, source)]
    scenarios = v["trace"].count("A.scenario(")
    slow = f"{problem_dir}/{v['dir']}" in SLOW
    after = "one line for each test, in any order, and then `BUILD SUCCESSFUL`"
    blocks = [
        ("h1", f"How to run: {p['num']}. {p['title']}"),
        ("p", f"**Version:** {v['v']}, {v['name']}"),
        ("p", "This folder is a complete Gradle project of its own. Follow the steps from top to bottom; steps 5 to 7 are optional."),
        ("h2", "Step 1: Check the tools"), *requirements(java, gradle),
        ("h2", "Step 2: Open the project folder"),
        ("p", "Get the collection once, if you do not have it yet:"),
        ("sh", f"git clone {REPOSITORY}\ncd problems/gradle-java"),
        ("p", "From the `gradle-java` folder, go to this project:"),
        ("sh", f"cd {problem_dir}\ncd {v['dir']}"),
        ("h2", "Step 3: Run the tests"),
        ("sh", "./gradlew test"),
        windows(),
        ("p", f"You should see {after}:"),
        ("out", "\n".join(lines + ["", "BUILD SUCCESSFUL"])),
    ]
    if any("[1] ..." in line for line in lines):
        blocks.append(("p", "A line with `[1] ...` stands for several: that test runs once for each of its inputs, and Gradle shows the number and the values."))
    if "MyHashMapTest" in tests:
        blocks.append(("p", f"`MyHashMapTest` tests the hash table that the solution uses; `{main}` tests the solution itself."))
    if slow:
        blocks.append(("p", "**This version is slow on purpose**, so the tests take several seconds or more."))
    blocks += [
        ("p", "Gradle does not repeat tests if nothing has changed; it only says `BUILD SUCCESSFUL`. To run them again anyway:"),
        ("sh", "./gradlew test --rerun"),
        ("h2", "Step 4: Watch the animation"),
        ("p", "Open `animation/index.html` in a browser, by double click or with one of these commands:"),
        ("sh", "open animation/index.html        # macOS\nxdg-open animation/index.html    # Linux\nstart animation\\index.html       # Windows"),
        ("p", f"Choose the **Walkthrough** tab, pick {'one of the ' + str(scenarios) + ' scenarios' if scenarios > 1 else 'the scenario'} and press **Play**. "
              "It works offline. Space plays or pauses, the arrow keys go step by step, and N turns the voice on or off."),
        ("h2", "Step 5: Try your own input"),
        ("p", f"Open `{main}.java`, add a test with a new name and your own values, and run `./gradlew test` again. The file is in this folder:"),
        ("out", f"src/test/java/{package_path}"),
    ]
    example = first_test(tests[main])
    if example:
        blocks += [("p", "This test of the file shows how it is done:"), ("java", example)]
    if len(tests) > 1:
        blocks += [("p", "To run only the tests of the solution:"), ("sh", f"./gradlew test --tests {main} --rerun")]
    blocks += [
        ("h2", "Step 6: Open it in an IDE"),
        ("p", "In IntelliJ IDEA, choose **File > Open** and select this folder. It recognizes the Gradle project; then use the green arrow next to a test."),
        ("h2", "Step 7: Clean up"),
        ("p", "This removes the `build` folder and stops the Gradle process in the background:"),
        ("sh", "./gradlew clean\n./gradlew --stop"),
        ("h2", "If something does not work"), *problems(),
    ]
    return blocks


def root_guide(problem_count, version_count, java, gradle):
    return [
        ("h1", "How to run the Java LeetCode collection"),
        ("p", f"The collection has {problem_count:,} problems with {version_count:,} versions. Every version (`v1-…`, `v2-…`) is a Gradle project of its own and has "
              "its own guide, `HOW_TO_RUN.md`, `.html` and `.pdf`, with its exact commands and the output to expect. This guide shows how to run any of them."),
        ("h2", "Step 1: Check the tools"), *requirements(java, gradle),
        ("h2", "Step 2: Get the collection"),
        ("sh", f"git clone {REPOSITORY}\ncd problems/gradle-java"),
        ("h2", "Step 3: Choose a problem"),
        ("p", "Open `index.html` in a browser. You can search it, filter it and follow the best order for learning. "
              "Each version links to its project and to its animation (the triangle). `LEARNING_ORDER.html` is a checklist that remembers your progress."),
        ("sh", "open index.html        # macOS\nxdg-open index.html    # Linux\nstart index.html       # Windows"),
        ("h2", "Step 4: Run one version"),
        ("p", "Go to the folder of the version and start its tests:"),
        ("sh", "cd 0001-two-sum/v2-one-pass-hash-map\n./gradlew test"),
        windows(),
        ("p", "Every test is listed with `PASSED` or `FAILED`, and the last lines say `BUILD SUCCESSFUL`. Go back to the main folder:"),
        ("sh", "cd ../.."),
        ("h2", "Step 5: Run all versions of a problem"),
        ("p", "On macOS and Linux, a loop runs them one after the other:"),
        ("sh", "for v in 0001-*/v*/; do (cd \"$v\" && ./gradlew test); done"),
        ("h2", "Step 6: Run everything"),
        ("p", "In the `gradle-java` folder. The projects are tested in batches of 34, which takes long:"),
        ("sh", "./gradlew testAll"),
        ("p", "One batch alone, for example the first or a failed one:"),
        ("sh", "./gradlew testBatch -Pbatch=1"),
        ("h2", "Step 7: Check the animations"),
        ("p", "To watch an animation, open `animation/index.html` of any version. To play all steps of several animations automatically, install Node.js and then Playwright once:"),
        ("sh", "npm install --no-save playwright\nnpx playwright install chromium\nnode tools/check_animations.js 0001-two-sum/v*/"),
        ("h2", "Step 8: Change or add a problem"),
        ("p", "Edit its definition in `tools/problems/`, not the problem folder, and generate all projects again (needs Python 3):"),
        ("sh", "python3 tools/generate.py"),
        ("h2", "Step 9: Clean up"),
        ("p", "Run `./gradlew clean` in the folder of a version to remove its build output. This stops the Gradle processes in the background:"),
        ("sh", "./gradlew --stop"),
        ("h2", "If something does not work"), *problems(),
    ]
