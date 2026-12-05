import io.shiftleft.semanticcpg.language.*
import io.joern.dataflowengineoss.language.*
import java.nio.file.{Files, Paths}

@main def exec(
  cpgFile: String,
  language: String,
  output: String
): Unit = {

  importCpg(cpgFile)

  def sources = language match {
    case "python" =>
      cpg.call.name("get")

    case "javascript" =>
      cpg.call.code(".*req\\.query.*")

    case "java" =>
      cpg.call.name("getParameter")

    case _ =>
      throw new IllegalArgumentException("Unsupported language")
  }

  def sinks = language match {
    case "python" =>
      cpg.call.name("raw|text").argument(1)

    case "javascript" =>
      cpg.call.name("query|raw").argument(1)

    case "java" =>
      cpg.call.name(
        "createQuery|createNativeQuery|query|queryForList"
      ).argument(1)

    case _ =>
      throw new IllegalArgumentException("Unsupported language")
  }

  def dynamicSql = language match {
    case "python" | "javascript" =>
      cpg.call.name(".*formatString.*")
        .code("(?is).*SELECT.*")

    case "java" =>
      cpg.call.name("<operator>.addition")
        .code("(?is).*SELECT.*")

    case _ =>
      throw new IllegalArgumentException("Unsupported language")
  }

  def verifiedSql =
    dynamicSql.where(_.reachableBy(sources))

  val findings = sinks
    .reachableBy(verifiedSql)
    .file.name.dedup.l.sorted

  Files.writeString(
    Paths.get(output),
    findings.mkString("\n") + "\n"
  )

  println(s"Language: $language")
  println(s"Detected files: ${findings.size}")
  findings.foreach(println)
}
