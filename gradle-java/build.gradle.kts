import javax.inject.Inject
import org.gradle.process.ExecOperations

abstract class TestAll @Inject constructor(private val execOps: ExecOperations) : DefaultTask() {
    @get:Input abstract val batchCount: Property<Int>
    @get:Input abstract val extraArgs: ListProperty<String>
    @get:Internal abstract val rootDir: DirectoryProperty

    @TaskAction
    fun run() {
        val dir = rootDir.get().asFile
        val windows = System.getProperty("os.name").startsWith("Windows")
        val wrapper = dir.resolve(if (windows) "gradlew.bat" else "gradlew").path
        val failed = (1..batchCount.get()).filter { n ->
            logger.lifecycle("=== batch $n of ${batchCount.get()}")
            execOps.exec {
                workingDir = dir
                commandLine(listOf(wrapper, "testBatch", "-Pbatch=$n", "--continue", "--console=plain") + extraArgs.get())
                isIgnoreExitValue = true
            }.exitValue != 0
        }
        if (failed.isNotEmpty()) throw GradleException("Tests failed in batches $failed (rerun one: ./gradlew testBatch -Pbatch=N)")
    }
}

tasks.register<TestAll>("testAll") {
    group = "verification"
    description = "Runs the tests of every standalone solution project, batch by batch."
    batchCount = gradle.extra["batchCount"] as Int
    extraArgs = if (gradle.startParameter.isRerunTasks) listOf("--rerun-tasks") else emptyList()
    rootDir = layout.projectDirectory
}

tasks.register("testBatch") {
    group = "verification"
    description = "Runs the tests of one batch of projects: -Pbatch=N."
    dependsOn(gradle.includedBuilds.map { it.task(":test") })
}
