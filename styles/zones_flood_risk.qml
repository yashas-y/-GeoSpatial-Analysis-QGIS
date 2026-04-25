<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis version="3.34" styleCategories="Symbology|Labeling">
  <renderer-v2 type="categorizedSymbol" attr="flood_risk" symbollevels="0">
    <categories>
      <category symbol="0" value="high" label="High Risk" render="true"/>
      <category symbol="1" value="medium" label="Medium Risk" render="true"/>
      <category symbol="2" value="low" label="Low Risk" render="true"/>
    </categories>
    <symbols>
      <symbol type="fill" name="0" alpha="0.45">
        <layer class="SimpleFill">
          <prop k="color" v="231,76,60,115"/>
          <prop k="outline_color" v="44,62,80,255"/>
          <prop k="outline_width" v="0.5"/>
        </layer>
      </symbol>
      <symbol type="fill" name="1" alpha="0.45">
        <layer class="SimpleFill">
          <prop k="color" v="243,156,18,115"/>
          <prop k="outline_color" v="44,62,80,255"/>
          <prop k="outline_width" v="0.5"/>
        </layer>
      </symbol>
      <symbol type="fill" name="2" alpha="0.45">
        <layer class="SimpleFill">
          <prop k="color" v="39,174,96,115"/>
          <prop k="outline_color" v="44,62,80,255"/>
          <prop k="outline_width" v="0.5"/>
        </layer>
      </symbol>
    </symbols>
  </renderer-v2>
</qgis>
