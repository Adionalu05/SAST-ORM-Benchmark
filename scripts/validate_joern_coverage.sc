@main def exec(cpgFile: String, output: String): Unit = {
  importCpg(cpgFile)

  val files = cpg.file.name.l.distinct.sorted

  java.nio.file.Files.write(
    java.nio.file.Paths.get(output),
    files.mkString("\n").getBytes(
      java.nio.charset.StandardCharsets.UTF_8
    )
  )

  println("CPG file nodes: " + files.size)
  println("Coverage export completed")
}
