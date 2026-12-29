# Point names

Every concrete Utah point has two required string slots with defaults:

```xeto
UtahChWVlvPos: UtahValvePos & UtahHisSampledMajorEquip {
  navNameShort: Str "ChWVlvPos"
  navNameLong: Str "Chilled Water Valve Position Command"
  chilled
  water
  navName: "ChWVlvPos"
}
```

`navNameShort` is the compact identifier used in tight displays. Use letters and
digits, preserving familiar abbreviations and existing spelling where correct.
`navNameLong` is the human-readable label. Spell out abbreviations and use title
case, single spaces, and meaningful component and operating-condition qualifiers.
Neither name contains site identity or units. Units remain in `unit`.

The existing `navName` remains unchanged for compatibility. The new names are
ordinary record slots, not spec metadata. They have defaults and are not invariant,
so equipment slots or downstream site models can specialize them.

## Vocabulary and ordering

Use system/medium, component/location, operating condition, quantity, then role.
For example, **Zone Discharge Air Unoccupied Cooling Maximum Flow Setpoint**.
Use natural word order for entering/leaving coil measurements, such as
**Chilled Water Coil Entering Water Temperature**.

| Meaning | Wording |
| --- | --- |
| Analog actuator output | Position Command / Speed Command |
| Measured actuator response | Position Feedback / Speed Feedback |
| Binary control output | Command |
| Permission to operate | Enable Command |
| Observed operating state | Status |
| Control target | Setpoint |
| Effective target | Effective … Setpoint |
| Manual override | Override |
| Fault indication | Alarm |
| DP / CO2 / DX | Differential Pressure / Carbon Dioxide / Direct Expansion |

Keep Supply, Discharge, Return, Outside, Mixed, Exhaust, and Relief distinct.
Keep occupied/unoccupied, minimum/maximum, heating/cooling, and command/feedback
distinctions. Sensor measurements normally omit the word Sensor.

## Uniqueness and inheritance

Both names must be unique, ignoring case, among point slots on one equipment
model, including inherited and optional slots. The same meaning may reuse a name
on different equipment or in another library. Qualified spec names remain the
global identifiers; friendly labels are not database keys.

Give repeated components explicit numbers at the equipment slot: for example,
**Direct Expansion Cooling Stage 2 Command** and **Heat Pump Compressor 2 Status**.
Generic abstract templates do not require display defaults unless used directly
by equipment. History mixins intentionally do not contribute display names.
Every usable equipment point slot must resolve both names.

The VAV model retains separate sampled and change-of-value flow-setpoint slots;
the latter explicitly says **with Change of Value History**. Its `coolFlowSp` and
`heatFlowSp` slots use their equipment-role labels, while the separate maximum
slots explicitly say Maximum. Existing inherited tags and history behavior are
unchanged; naming is not a correction of those older modeling choices.

## Validation

Run `python scripts/build.py`. After compilation, the build runs
`scripts/check_point_names.fan` against the installed binaries without Utah
source. It checks every concrete point, verifies names survive instantiation,
and checks effective point-query slots on every equipment type for missing names,
formatting problems, and collisions. This includes abstract equipment templates.

Semantic wording still needs review: a compiler cannot determine whether a
particular controller signal really represents a command or measured feedback.

## Existing records

Loading the updated libraries does not backfill existing project records or
switch applications to displaying the new tags. A record migration should resolve
the equipment slot when available (to retain stage/component qualifiers), preview
the two values, preserve intentional site overrides, then write the approved
changes. UI consumers can choose short or long names independently of `navName`.
