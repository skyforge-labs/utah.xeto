// Validate effective names against compiled libraries, including inherited slots.
using xeto

class CheckPointNames
{
  Int errors := 0
  Int points := 0
  Int slots := 0

  Void main()
  {
    libs := ["utah", "utah.ahu", "utah.terminal", "utah.hotwater", "utah.chilledwater", "utah.meter"]
    ns := XetoEnv.cur.resolveNamespace(libs)
    point := ns.spec("ph::Point")
    equip := ns.spec("ph::Equip")
    libs.each |lib|
    {
      ns.lib(lib).types.each |s|
      {
        if (s.isa(point) && !s.meta.has("abstract"))
        {
          points++
          check(s)
          rec := ns.instantiate(s) as Dict
          if (rec.get("kind")?.toStr == "Marker" || !rec.has("kind"))
            fail("${s.qname}: missing measurement kind")
          if (rec.has("cmd") && rec.has("sensor"))
            fail("${s.qname}: point cannot be both a command and a sensor")
          tags := Str[,]
          rec.each |v, k| { tags.add(k) }
          vals := ["navName", "navNameShort", "kind", "unit", "hisMode", "hisCollectInterval"].map |k->Str| { rec.get(k)?.toStr ?: "" }
          echo("POINT\t" + s.qname + "\t" + vals.join("\t") + "\t" + tags.join(","))
          ["navNameShort", "navNameLong"].each |tag|
          {
            if (rec?.get(tag) != s.slot(tag, false)?.meta?.get("val"))
              fail("${s.qname}: instantiated $tag differs from default")
          }
        }
        if (s.isa(equip))
        {
          names := Str:Str[:]
          s.slots.each |query|
          {
            if (query.isQuery)
              query.slots.each |p|
              {
                if (p.isa(point))
                {
                  slots++
                  check(p)
                  ["navNameShort", "navNameLong"].each |tag|
                  {
                    val := p.slot(tag, false)?.meta?.get("val") as Str
                    if (val != null)
                    {
                      key := tag + ":" + val.lower
                      prev := names[key]
                      if (prev != null) fail("${s.qname}: duplicate $tag '$val' in $prev and ${p.name}")
                      names[key] = p.name
                    }
                  }
                }
              }
          }
        }
      }
    }
    fixtures := [
      "utah::UtahDxClgStageCmdSts": "sensor !cmd run hisMode=cov",
      "utah::UtahDxClgStageCmd": "cmd !sensor run hisMode=cov",
      "utah::UtahElecApparentPower": "sensor total import apparent unit=kVA",
      "utah.chilledwater::UtahChlrStg2Cmd": "cmd stage=2 navNameShort=ChlrStg2Cmd",
      "utah.hotwater::UtahBlrNatGasVolume": "sensor naturalGas volume unit=Ccf hisTotalized hisMode=consumption",
      "utah::UtahZoneDaFlow": "sensor discharge flow unit=cfm hisMode=sampled hisCollectInterval=10min",
    ]
    fixtures.each |rules, q|
    {
      rec := (Dict)ns.instantiate(ns.spec(q))
      rules.split.each |rule|
      {
        parts := rule.split('=')
        ok := rule.startsWith("!") ? !rec.has(rule[1..-1]) : rec.has(parts.first)
        if (!ok || (parts.size == 2 && rec.get(parts.first).toStr != parts.last))
          fail("$q expected $rule")
      }
    }
    [
      "utah.ahu::UtahAhu": "daFanCmd utah.ahu::UtahDaFanCmd",
      "utah.terminal::UtahVav": "daFlow utah::UtahZoneDaFlow",
      "utah.chilledwater::UtahChiller": "chlrStg2Cmd utah.chilledwater::UtahChlrStg2Cmd",
      "utah.hotwater::UtahBoiler": "blrGasVolume utah.hotwater::UtahBlrNatGasVolume",
      "utah.meter::UtahElecSiteMeter": "power utah::UtahElecPower",
    ].each |rule, q|
    {
      spec := ns.spec(q)
      if (!spec.slot("points").slot(rule.split.first).isa(ns.spec(rule.split.last)))
        fail("$q expected $rule")
      if (!spec.slot("siteRef").isa(ns.spec("sys::Ref"))) fail("$q missing site reference")
    }
    if (points < 714 || slots < 2114) fail("Unexpected coverage: $points points, $slots slots")
    if (errors > 0) throw Err("$errors model errors")
    echo("PASS: $points concrete point types and $slots equipment point slots have valid names")
  }

  Void check(Spec s)
  {
    ["navNameShort", "navNameLong"].each |tag|
    {
      val := s.slot(tag, false)?.meta?.get("val") as Str
      if (val == null || val.trim.isEmpty || val != val.trim)
        fail("${s.qname}: missing or invalid $tag")
      else if (tag == "navNameShort" && !Regex<|[A-Za-z][A-Za-z0-9]*|>.matches(val))
        fail("${s.qname}: $tag must be an alphanumeric short name: $val")
      else if (tag == "navNameLong" && (val.contains("  ") || !val[0].isUpper))
        fail("${s.qname}: $tag must use title case and single spaces: $val")
    }
  }

  Void fail(Str msg) { errors++; echo("ERROR: $msg") }
}
