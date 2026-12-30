# How to run: 1648. Sell Diminishing-Valued Colored Balls

**Version:** v1, Sell one ball at a time

This folder is a complete Gradle project of its own. Follow the steps from top to bottom; steps 5 to 7 are optional.

## Step 1: Check the tools

You need a JDK, version 17 or newer, to start Gradle. Gradle 9.8.2 itself, JDK 25 and JUnit are downloaded automatically if they are missing, so the first run needs an internet connection and takes longer.

* **macOS:** `brew install --cask temurin` (needs Homebrew), or the installer from [adoptium.net](https://adoptium.net)
* **Ubuntu / Debian:** `sudo apt install openjdk-21-jdk`
* **Windows:** the installer from [adoptium.net](https://adoptium.net)

Check that it is available:

```bash
java -version
```

## Step 2: Open the project folder

Get the collection once, if you do not have it yet:

```bash
git clone https://github.com/jk-boot-up/problems.git
cd problems/gradle-java
```

From the `gradle-java` folder, go to this project:

```bash
cd 1648-sell-diminishing-valued-colored-balls
cd v1-sell-one-ball-at-a-time
```

## Step 3: Run the tests

```bash
./gradlew test
```

**On Windows**, write `.\gradlew.bat` instead of `./gradlew` in all commands.

You should see one line for each test, in any order, and then `BUILD SUCCESSFUL`:

```text
SellColoredBallsTest > examples() PASSED

BUILD SUCCESSFUL
```

**This version is slow on purpose**, so the tests take several seconds or more.

Gradle does not repeat tests if nothing has changed; it only says `BUILD SUCCESSFUL`. To run them again anyway:

```bash
./gradlew test --rerun
```

## Step 4: Watch the animation

Open `animation/index.html` in a browser, by double click or with one of these commands:

```bash
open animation/index.html        # macOS
xdg-open animation/index.html    # Linux
start animation\index.html       # Windows
```

Choose the **Walkthrough** tab, pick the scenario and press **Play**. It works offline. Space plays or pauses, the arrow keys go step by step, and N turns the voice on or off.

## Step 5: Try your own input

Open `SellColoredBallsTest.java`, add a test with a new name and your own values, and run `./gradlew test` again. The file is in this folder:

```text
src/test/java/com/jk/explore/problems/leetcode/p1648/v1
```

This test of the file shows how it is done:

```java
@Test
void examples() {
    assertEquals(14, solution.maxProfit(new int[]{2, 5}, 4));
    assertEquals(19, solution.maxProfit(new int[]{3, 5}, 6));
    assertEquals(110, solution.maxProfit(new int[]{2, 8, 4, 10, 6}, 20));
    assertEquals(21, solution.maxProfit(new int[]{1000000000}, 1000000000));
    assertEquals(373219333, solution.maxProfit(new int[]{497978859, 167261111, 483575207, 591815159}, 836556809));
}
```

## Step 6: Open it in an IDE

In IntelliJ IDEA, choose **File > Open** and select this folder. It recognizes the Gradle project; then use the green arrow next to a test.

## Step 7: Clean up

This removes the `build` folder and stops the Gradle process in the background:

```bash
./gradlew clean
./gradlew --stop
```

## If something does not work

* **`JAVA_HOME is not set` or `java: command not found`:** install a JDK as in step 1 and open a new terminal.
* **Gradle says that it needs a newer JVM:** the installed Java is older than 17. Install a newer one.
* **`./gradlew: No such file or directory`:** the terminal is in the wrong folder. Go back to step 2.
* **`Permission denied`:** run `chmod +x gradlew` once.
* **A download fails, for example with `429 Too Many Requests`:** wait a minute and run the command again.
* **A test says `FAILED`:** the lines below it show the reason. The report in `build/reports/tests/test/index.html` has the details.
