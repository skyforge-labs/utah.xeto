// Exercise the same manifest parser and per-library compiler as GithubRepo.fetch.
using xeto
using xetom
using xetoc
using haystack

class GithubInstall
{
  Void main(Str[] args)
  {
    env := XetoEnv.cur
    repo := GithubRepo(RemoteRepoInit(env, "utah", `https://github.com/skyforge-labs/utah.xeto`, Etc.dict0, env.workDir))
    src := File.os(args.first)
    vars := BuildVars((src + `xeto-build.props`).readProps)
    version := Version(vars.vars["utah.version"])
    args[1..-1].each |name|
    {
      dir := src + (name + "/").toUri
      compiler := XetoCompiler.init
      {
        it.libName = name
        it.input = dir + `lib.xeto`
        it.srcBuildVars = vars
      }
      meta := compiler.parseLibMeta
      if (meta.name != name || meta.version != version || meta.doc.isEmpty)
        throw Err("Invalid installer metadata for $name")
      ver := RemoteLibVersion(name, version, meta.doc, meta.depends(false))
      files := Str:Str[:]
      dir.listFiles.each |file| { files[file.name] = file.readAllStr }
      zip := repo.compileLibZip(ver, files, vars.vars)
      file := env.workDir + `lib/xeto/${name}.xetolib`
      file.out.writeBuf(zip).close
      echo("GitHub install: $name $version")
    }
  }
}
