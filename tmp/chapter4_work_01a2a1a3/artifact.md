# 第四章版式依据
D:\综述-三要素\第三章_激光加工三要素控制逻辑_扩展重写版.docx
68884f0f12c79218496f6b5d070413de2853941dacc6f4fd74598a8197012deb
Word 9 pages. One portrait A4 section. See template-reference-render/proof.pdf and nine images. Paragraph, page and table patterns inspected.
Body of document.xml is replaceable except for sectPr, per chapter content. Use explicit title / Heading 1 / Normal / 4-column Table Grid / captions / reference paragraphs. Match all template run and paragraph styles. New chapter has four subsections. Change chapter number and label in header1.xml and preserve footer1.xml PAGE. Comments and highlight only for evidence gaps. Keep original untouched. Preserve all remaining template structure.
## Reference XML for section, styles and editable elements
<w:sectPr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape" w:rsidR="00FC693F" w:rsidRPr="0006063C" w:rsidSect="00034616">
  <w:headerReference w:type="default" r:id="rId9"/>
  <w:footerReference w:type="default" r:id="rId10"/>
  <w:pgSz w:w="11906" w:h="16838"/>
  <w:pgMar w:top="1332" w:right="1417" w:bottom="1276" w:left="1502" w:header="595" w:footer="595" w:gutter="0"/>
  <w:cols w:space="720"/>
  <w:docGrid w:linePitch="360"/>
</w:sectPr>

<w:style xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" w:type="paragraph" w:default="1" w:styleId="Normal">
  <w:name w:val="Normal"/>
  <w:qFormat/>
  <w:rsid w:val="00FC693F"/>
  <w:pPr>
    <w:spacing w:line="341" w:lineRule="auto" w:after="100"/>
    <w:ind w:firstLine="420"/>
  </w:pPr>
  <w:rPr>
    <w:rFonts w:ascii="宋体" w:hAnsi="宋体" w:eastAsia="宋体"/>
    <w:sz w:val="21"/>
  </w:rPr>
</w:style>

<w:style xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" w:type="paragraph" w:styleId="Title">
  <w:name w:val="Title"/>
  <w:basedOn w:val="Normal"/>
  <w:next w:val="Normal"/>
  <w:link w:val="TitleChar"/>
  <w:uiPriority w:val="10"/>
  <w:qFormat/>
  <w:rsid w:val="00FC693F"/>
  <w:pPr>
    <w:keepNext/>
    <w:spacing w:after="120" w:line="240" w:lineRule="auto" w:before="0"/>
    <w:contextualSpacing/>
  </w:pPr>
  <w:rPr>
    <w:rFonts w:asciiTheme="majorHAnsi" w:eastAsiaTheme="majorEastAsia" w:hAnsiTheme="majorHAnsi" w:cstheme="majorBidi" w:ascii="黑体" w:hAnsi="黑体" w:eastAsia="黑体"/>
    <w:b/>
    <w:color w:val="000000"/>
    <w:spacing w:val="5"/>
    <w:kern w:val="28"/>
    <w:sz w:val="34"/>
    <w:szCs w:val="52"/>
  </w:rPr>
</w:style>

<w:style xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" w:type="paragraph" w:styleId="Heading1">
  <w:name w:val="heading 1"/>
  <w:basedOn w:val="Normal"/>
  <w:next w:val="Normal"/>
  <w:link w:val="Heading1Char"/>
  <w:uiPriority w:val="9"/>
  <w:qFormat/>
  <w:rsid w:val="00FC693F"/>
  <w:pPr>
    <w:keepNext/>
    <w:keepLines/>
    <w:spacing w:before="220" w:after="120"/>
    <w:outlineLvl w:val="0"/>
  </w:pPr>
  <w:rPr>
    <w:rFonts w:asciiTheme="majorHAnsi" w:eastAsiaTheme="majorEastAsia" w:hAnsiTheme="majorHAnsi" w:cstheme="majorBidi" w:ascii="黑体" w:hAnsi="黑体" w:eastAsia="黑体"/>
    <w:b/>
    <w:bCs/>
    <w:color w:val="000000"/>
    <w:sz w:val="29"/>
    <w:szCs w:val="28"/>
  </w:rPr>
</w:style>

<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
  <w:pPr>
    <w:pStyle w:val="Title"/>
    <w:spacing w:after="260"/>
    <w:jc w:val="center"/>
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="黑体"/>
      <w:b/>
      <w:sz w:val="34"/>
    </w:rPr>
    <w:t>第3章 光控—热控—冷加工：从能量调制到协同闭环</w:t>
  </w:r>
</w:p>

<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
  <w:pPr>
    <w:pStyle w:val="Heading1"/>
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="黑体"/>
      <w:b/>
      <w:sz w:val="29"/>
    </w:rPr>
    <w:t>3.1 从激光能量投送到材料响应控制</w:t>
  </w:r>
</w:p>

<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
  <w:pPr>
    <w:widowControl/>
  </w:pPr>
  <w:r>
    <w:t>激光加工之所以适用于精密制造，在于光能可被聚焦、整形并按预定路径投送到材料表面或内部。与刀具接触式去除相比，这种非接触能量输入能够在较小区域内触发材料去除、相变、缺陷生成或局部连接；超快激光又将能量输入压缩到极短时间尺度，使加工过程可以跨越从宏观形貌到微纳结构的多个尺度。对半导体制造而言，真正的难点不只是把光斑做小，而是让局域结构变化与器件功能、后续工艺及异质界面可靠性相容。</w:t>
  </w:r>
</w:p>

<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
  <w:pPr>
    <w:keepNext/>
    <w:spacing w:before="80" w:after="100"/>
    <w:ind w:firstLine="0"/>
    <w:jc w:val="center"/>
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="黑体"/>
      <w:b/>
      <w:color w:val="18324A"/>
      <w:sz w:val="20"/>
    </w:rPr>
    <w:t>表3-1  三要素控制逻辑及其可观测结果</w:t>
  </w:r>
</w:p>

<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
  <w:pPr>
    <w:widowControl/>
    <w:spacing w:line="252" w:lineRule="auto" w:after="64"/>
    <w:ind w:hanging="425" w:left="425"/>
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
      <w:sz w:val="18"/>
    </w:rPr>
    <w:t>[41] LIU X F, HONG M H. Heat-assisted pulsed laser processing induced nano-cracks for low kerf-loss and high-surface quality SiC wafer slicing[J]. Optics &amp; Laser Technology, 2025, 189: 113040. DOI:10.1016/j.optlastec.2025.113040.</w:t>
  </w:r>
</w:p>

<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
  <w:pPr>
    <w:pStyle w:val="Header"/>
    <w:spacing w:after="0"/>
    <w:jc w:val="right"/>
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
      <w:b w:val="0"/>
      <w:color w:val="6B7780"/>
      <w:sz w:val="17"/>
    </w:rPr>
    <w:t>综述第三章  |  光控—热控—冷加工</w:t>
  </w:r>
</w:p>

<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
  <w:pPr>
    <w:pStyle w:val="Footer"/>
    <w:spacing w:before="0"/>
    <w:jc w:val="center"/>
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
      <w:b w:val="0"/>
      <w:color w:val="6B7780"/>
      <w:sz w:val="18"/>
    </w:rPr>
    <w:t xml:space="preserve">— </w:t>
  </w:r>
  <w:fldSimple w:instr="PAGE"/>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
      <w:b w:val="0"/>
      <w:color w:val="6B7780"/>
      <w:sz w:val="18"/>
    </w:rPr>
    <w:t xml:space="preserve"> —</w:t>
  </w:r>
</w:p>

<w:tbl xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" xmlns:mo="http://schemas.microsoft.com/office/mac/office/2008/main" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:mv="urn:schemas-microsoft-com:mac:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:w10="urn:schemas-microsoft-com:office:word" xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk" xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
  <w:tblPr>
    <w:tblStyle w:val="TableGrid"/>
    <w:tblW w:type="auto" w:w="0"/>
    <w:jc w:val="center"/>
    <w:tblLayout w:type="fixed"/>
    <w:tblLook w:firstColumn="1" w:firstRow="1" w:lastColumn="0" w:lastRow="0" w:noHBand="0" w:noVBand="1" w:val="04A0"/>
  </w:tblPr>
  <w:tblGrid>
    <w:gridCol w:w="2247"/>
    <w:gridCol w:w="2247"/>
    <w:gridCol w:w="2247"/>
    <w:gridCol w:w="2247"/>
  </w:tblGrid>
  <w:tr>
    <w:trPr>
      <w:tblHeader w:val="true"/>
    </w:trPr>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1502"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="18324A"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b/>
            <w:color w:val="FFFFFF"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>控制层次</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1956"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="18324A"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b/>
            <w:color w:val="FFFFFF"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>要回答的问题</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="3033"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="18324A"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b/>
            <w:color w:val="FFFFFF"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>典型调节量</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="2296"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="18324A"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b/>
            <w:color w:val="FFFFFF"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>主要观察结果</w:t>
        </w:r>
      </w:p>
    </w:tc>
  </w:tr>
  <w:tr>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1502"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>光控：空间</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1956"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>能量作用在哪里、在材料内如何分布</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="3033"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>焦点、波前、光斑/偏振、焦深、扫描路径</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="2296"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>焦场位置与尺寸、改性体积、三维形貌</w:t>
        </w:r>
      </w:p>
    </w:tc>
  </w:tr>
  <w:tr>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1502"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="EEF3F6"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>热控：时间/能量</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1956"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="EEF3F6"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>能量以何种节奏输入并如何累积</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="3033"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="EEF3F6"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>脉宽、单脉冲能量、重频、脉冲间隔/簇、扫描重叠</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="2296"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="EEF3F6"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>载流子与热响应、应力波、屏蔽、加工窗口</w:t>
        </w:r>
      </w:p>
    </w:tc>
  </w:tr>
  <w:tr>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1502"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>冷加工：材料响应</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1956"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>目标区域应形成什么结构，非目标损伤允许到何种程度</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="3033"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>由光场与脉冲协同设定目标，不是独立旋钮</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="2296"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>晶格/相态/缺陷、去除或分离结果、功能保持</w:t>
        </w:r>
      </w:p>
    </w:tc>
  </w:tr>
  <w:tr>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1502"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="EEF3F6"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>闭环：过程反馈</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="1956"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="EEF3F6"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>如何判断当前状态并修正下一步输入</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="3033"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="EEF3F6"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>监测信号、状态估计、参数更新</w:t>
        </w:r>
      </w:p>
    </w:tc>
    <w:tc>
      <w:tcPr>
        <w:tcW w:type="dxa" w:w="2296"/>
        <w:vAlign w:val="center"/>
        <w:tcMar>
          <w:top w:w="90" w:type="dxa"/>
          <w:start w:w="100" w:type="dxa"/>
          <w:bottom w:w="90" w:type="dxa"/>
          <w:end w:w="100" w:type="dxa"/>
        </w:tcMar>
        <w:shd w:fill="EEF3F6"/>
      </w:tcPr>
      <w:p>
        <w:pPr>
          <w:spacing w:line="259" w:lineRule="auto" w:after="0"/>
          <w:ind w:firstLine="0"/>
        </w:pPr>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="宋体"/>
            <w:b w:val="0"/>
            <w:color w:val="222222"/>
            <w:sz w:val="17"/>
          </w:rPr>
          <w:t>重复性、良率、过程稳定性</w:t>
        </w:r>
      </w:p>
    </w:tc>
  </w:tr>
</w:tbl>

[Content_Types].xml 1994 479ad1a2258771db93540fbde6ad43e861d8d39dd2559e3f6db17286b11cc6ab edit
_rels/.rels 734 a9ae57efe9186f07d48303bcac5d54c7e359bf3f503939c03ad2954e5c59a5c4 retain
docProps/core.xml 981 c3ab97be5ba8fdb9de8981ff0da1b69f83d777236e04a34aa1f70ea038946579 edit
docProps/app.xml 1132 be664981c3141cddfc59362beb287ebf20d0773660e2dd6faac5968a5930a081 retain
word/document.xml 81035 9779781890e3235a85011ee1030f5aa29bf1f9048bd314cdb1002e95b10f5690 edit
word/_rels/document.xml.rels 1484 157ed86827865b095c9c6b39e7c3451315a4b0d6127daa8636026684d8b9df89 edit
word/styles.xml 349645 3897d64dc2adbdd3b2b6ba2495d02ba0c4f581bc73549d22e56c8cd2e646c068 retain
word/stylesWithEffects.xml 438131 463ae0928cf0d84775dbf8cf18d6c3029f6707c81bf590f6d6dd8757a5e93f15 retain
word/settings.xml 2535 51a0d348fe85965c66e4748a03c3c0d055d78455514f03cb121c334af7d73689 retain
word/webSettings.xml 438 349d36de7434d09f86987ff671d8814964a0588c1e630c06e562cda7e75e9f95 retain
word/fontTable.xml 2811 79385fb7f60247507ecaffc292e9ebd52ea0657b8634f629ba6fccc54011d6bb retain
word/theme/theme1.xml 10939 e3a8ab7db9ca7afca56f5f2820a56e8b660016c647773555b060b0a02ac76941 retain
customXml/item1.xml 262 a86086ffc5d8e83ebd6c71a55d1d2efaa31b137977f5f3a752366e1023612144 retain
customXml/_rels/item1.xml.rels 295 1ca6c9a64edcebe24ee703a54403611b322d96da33371779e742d2d3f7ed7a6c retain
customXml/itemProps1.xml 354 c542307b13ec29a8b546217bb37936ab4822e044b265d2952985ec3d6afed24e retain
word/numbering.xml 5513 70976f19cbcd896e51890859fe6ecb3467a5a7ad0c040160fedc5a1993cb09ce retain
word/header1.xml 1544 8e745035ff441966ff0d99d0e38968a2cf332f55575ac1ab9c2dea40776f947b edit
word/footer1.xml 1737 ee9339b00fc8eb8509732dbf936a2458924157a65c58a8b42c681ada5c812350 retain
docProps/thumbnail.jpeg 8324 96367138dc44ce09bf2c8f0f8e49348a1478d2c5c0af69bbc2bbc38b63cdcead retain