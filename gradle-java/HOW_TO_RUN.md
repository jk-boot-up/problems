# How to run the Java LeetCode collection

The collection has 1,100 problems with 2,266 versions. Every version (`v1-…`, `v2-…`) is a Gradle project of its own and has its own guide, `HOW_TO_RUN.md`, `.html` and `.pdf`, with its exact commands and the output to expect. This guide shows how to run any of them.

## Step 1: Check the tools

You need a JDK, version 17 or newer, to start Gradle. Gradle 9.8.2 itself, JDK 25 and JUnit are downloaded automatically if they are missing, so the first run needs an internet connection and takes longer.

* **macOS:** `brew install --cask temurin` (needs Homebrew), or the installer from [adoptium.net](https://adoptium.net)
* **Ubuntu / Debian:** `sudo apt install openjdk-21-jdk`
* **Windows:** the installer from [adoptium.net](https://adoptium.net)

Check that it is available:

```bash
java -version
```

## Step 2: Get the collection

```bash
git clone https://github.com/jk-boot-up/problems.git
cd problems/gradle-java
```

## Step 3: Choose a problem

Open `index.html` in a browser. You can search it, filter it and follow the best order for learning. Each version links to its project and to its animation (the triangle). `LEARNING_ORDER.html` is a checklist that remembers your progress.

```bash
open index.html        # macOS
xdg-open index.html    # Linux
start index.html       # Windows
```

## Step 4: Run one version

Go to the folder of the version and start its tests:

```bash
cd 0001-two-sum/v2-one-pass-hash-map
./gradlew test
```

**On Windows**, write `.\gradlew.bat` instead of `./gradlew` in all commands.

Every test is listed with `PASSED` or `FAILED`, and the last lines say `BUILD SUCCESSFUL`. Go back to the main folder:

```bash
cd ../..
```

## Step 5: Run all versions of a problem

On macOS and Linux, a loop runs them one after the other:

```bash
for v in 0001-*/v*/; do (cd "$v" && ./gradlew test); done
```

## Step 6: Run everything

In the `gradle-java` folder. The projects are tested in batches of 34, which takes long:

```bash
./gradlew testAll
```

One batch alone, for example the first or a failed one:

```bash
./gradlew testBatch -Pbatch=1
```

## Step 7: Check the animations

To watch an animation, open `animation/index.html` of any version. To play all steps of several animations automatically, install Node.js and then Playwright once:

```bash
npm install --no-save playwright
npx playwright install chromium
node tools/check_animations.js 0001-two-sum/v*/
```

## Step 8: Change or add a problem

Edit its definition in `tools/problems/`, not the problem folder, and generate all projects again (needs Python 3):

```bash
python3 tools/generate.py
```

## Step 9: Clean up

Run `./gradlew clean` in the folder of a version to remove its build output. This stops the Gradle processes in the background:

```bash
./gradlew --stop
```

## If something does not work

* **`JAVA_HOME is not set` or `java: command not found`:** install a JDK as in step 1 and open a new terminal.
* **Gradle says that it needs a newer JVM:** the installed Java is older than 17. Install a newer one.
* **`./gradlew: No such file or directory`:** the terminal is in the wrong folder. Go back to step 2.
* **`Permission denied`:** run `chmod +x gradlew` once.
* **A download fails, for example with `429 Too Many Requests`:** wait a minute and run the command again.
* **A test says `FAILED`:** the lines below it show the reason. The report in `build/reports/tests/test/index.html` has the details.
