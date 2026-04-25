<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis version="3.34" styleCategories="Symbology">
  <renderer-v2 type="graduatedSymbol" attr="aqi" symbollevels="0">
    <ranges>
      <range symbol="0" lower="0" upper="50" label="Good (0-50)" render="true"/>
      <range symbol="1" lower="50" upper="100" label="Moderate (50-100)" render="true"/>
      <range symbol="2" lower="100" upper="150" label="Unhealthy-Sensitive (100-150)" render="true"/>
      <range symbol="3" lower="150" upper="500" label="Unhealthy (150+)" render="true"/>
    </ranges>
    <symbols>
      <symbol type="marker" name="0"><layer class="SimpleMarker"><prop k="name" v="triangle"/><prop k="color" v="39,174,96,255"/><prop k="size" v="5"/></layer></symbol>
      <symbol type="marker" name="1"><layer class="SimpleMarker"><prop k="name" v="triangle"/><prop k="color" v="241,196,15,255"/><prop k="size" v="5"/></layer></symbol>
      <symbol type="marker" name="2"><layer class="SimpleMarker"><prop k="name" v="triangle"/><prop k="color" v="230,126,34,255"/><prop k="size" v="5"/></layer></symbol>
      <symbol type="marker" name="3"><layer class="SimpleMarker"><prop k="name" v="triangle"/><prop k="color" v="231,76,60,255"/><prop k="size" v="5"/></layer></symbol>
    </symbols>
  </renderer-v2>
</qgis>
