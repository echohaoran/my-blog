---
title: "CSS"
published: 2026-04-08
category: "前端学习"
lang: "zh"
draft: false
tags:
  - "前端基础"
  - "CSS"
series: "前端开发"
description: "早期 CSS 基础语法学习摘录，整理选择器、字体与文本属性、引入方式及常见布局规则，归档备查。"
legacyNote: true
---

## 语法规范:
- 语法:
	- `h1 {color:red; font-size:25px;}`:`h1`<sup>选择器</sup>`color`:<sup>属性</sup>`red`:<sup>值</sup>
		- 需要写在头文件的`<style>`标签内
	- 紧凑格式:`h1 {color:red; font-size:25px;}`
	- *展开格式*:
				h1 {
				color:red;
				font-size:25px;
				}```
		- <small>都是用小写</small>
		- <small>属性值前面,冒号和后面保留空格</small>
		- <small>选择器,如<i> p h1 </i>后面也需要保留一个空格</small>
- 选择器:
	- 基础选择器:
		- 标签选择器:使用标签名选择,如`p` `h1` `div`等,将整个选择类型都进行修改
		- **类选择器**:单独指定某个或者某几个
			```css
			/*头文件head内
				#指定一个属性并命名为sample*/
			 <style>
				.sample {
					color: blue;
				}
			/* body内
				#在标签中使用class调用类选择器sample的属性
					#可用于不同的标签类型*/
			<ul>
				<li class="sample">冰雨</li>
			</ul>

			<div class="sample">陈楚生</div>
			```
			- 多类名:给一个标签贴上多个类名
				- 类名之间需要用空格隔开
					```css
					  <head> 
					    <style>
					        .font-red {
					            color: red;
					        }
					        .font35 {
					            font-size: 55px;
					        }
					    </style>
					</head>
					<body>
					    <div class="font-red font35">刘德华</div>
					</body>
					</html>
					```
		- id选择器:
			```css
			/*定义*/
				<head>
					<style>
					#id名 {
						属性1: 值1;
						...
						}
					#pink {
						color: pink;
						}
					</style>
				</head>
				/*使用*/
				<body>
					<div id="pink">迈克尔·杰克逊</div>
			```
			-  <small>每个id都是唯一的,<b><i>只能调用一次</i></b></small>
		- 通配符选择器:
			- 使用`*`定义,`*`表示所有,将所有标签都定义为其值
				```css
				<sylte>
					* {
					color: red;
					}
				</style>
				```
- 复合选择器:
	- 复合选择器是建立在基础选择器之上,由基础选择器组合而来
		- **后代选择器**:
			- 可以选择父元素里面的子元素
			- 从父到子依此书写,用空格隔开`父元素` `空格` `子元素` `{样式}`
			- `ul li { }`即可选择到`ul`元素下的`li`元素
		- 子选择器
			- 只选择最<i>近一级的子元素</i>`"亲儿子"`,不影响之下层级的元素
		- **并集选择器**
			- 可以选择多组标签,同时定义样式,通过`,`英文逗号连接多个标签
			- 并集选择器每一个选中的选择都会`竖相排列`
		- 伪类选择器
			- 用于添加效果
			- 用`:`进行标识
				- 链接伪类:
					- `a:link`:选择所有未被访问的链接
					- `a:visited`选择所有已经被访问的链接
					- *`a:hover`选择鼠标指针聚焦的链接*
					- `a:active`选择活动链接<sup>鼠标点击后还未弹起的链接</sup>
						- *TIPS:
							- *必须按照`link` `visited` `hover` `active`顺序编写
							- *链接都有默认颜色,所以要单独指定样式*
							- <b>最常用的</b>👇
							```css
							 /*a是标签选择器 所有的链接*/
							a {
							color:gray;
							}
							/* :hover是连接伪选择器,鼠标经过*/
							a:hover {
							color: red;/*鼠标经过,链接由灰变红*/
							}
							```
				- focus伪类选择器
					- 用于获取焦点

## 字体属性
- 字体系列
	- `font-family:"微软雅黑"`
		```css
			<head>
			    <style>
			        h2 {
			            font-family: '黑体';
			            font-size: 30px;
			        }
			        p {
			            font-family: 'Microsoft Yahei' 'Herago Sans GB';
			            font-size: 20px;
			            font-weight: bold;
			        }
			    </style>
			</head>
			
			<body>
			   <h2>蜜桃成熟时</h2>
			    <p>那一抹最漂亮的粉</p>
			    <p>优雅,淡然,纯净</p>
			    <p>上吧,在不上人家就走啦!</p>
			```
	- `font-size: 20px`:设定文字大小
	- `font-weight`:文字粗细`normal` `bold` `bolder` `loghter` 也可由100~900指定粗细如:`font-weight: 700`,提倡使用数字标记粗细
		- `normal`=400
		- `bold` = 700
	- `font-style`:文字样式
		- `normal` 默认显示
		- `italic` 倾斜显示
- 复合属性:
	- `font: font-style font-weight font-size/font-height font-family`
		```css
	div {
	font: font-style font-weight font-size/line-height font-family
	}
	/*必须严格按照 风格|粗细|字号|字体 顺序排列*/
	
	/*案例*/
        h2 {
            font-style: normal;
            font-weight: bold;
            font-size: 30px;
            font-family: 'Microsoft YaHei';
        }
	/*可以写为*/
	h2{
	font: normal bold 30px 'Microsoft Yahei'
	}
								```
## 文本属性
- 文本颜色
	- `color: red;`
		- 可以用颜色词如:`pink` `blue` `gray`
		- 可以用十六进制`#F3F3F3`
		- 可以用RGB代码`rgb(255,0,0)`括号中的值分别对应三原色
- 对齐文本
	- `text-align`:只能用于水平对齐
		- `text-align:` `left` 左对齐 `right`右对齐 `center`居中
- 装饰文本
	- `text-decoration`:给文字添加`下划线` `删除线` `下划线` 等装饰
		- `none`默认'无' 
		- `underline`下划线 
		- `overline`上划线
		- `line-through`删除线
- 文本缩进
	- `text-indent`:首段落缩进
		```css
			div {
			text-indent: 32px;/*缩进多少用值表示*/
			}
			```
		- `px`像素
		- `em`文字的大小
- 行间距
	- `line-height`:文字与文字之间的距离
		- `line-height: 25px`使用像素为值,<u><b>行高是包含文字大小的</b></u>
## CSS引入方式
- 样式表
	- <s>行内样式表(行内式)</s>
		- `<div` `style="font-size: 20px"?>`直接在标签中加入`style`属性,且使用`"` 双引号包含需要设置的样式
	- 内部样式表(嵌入式)
		- 将所有需要的`css`都放在`<style>`标签中
		- `<style>`标签于`html`文件中,一般于`<head>`标头中
		- <small><u>清晰直观,但是未与html分开不便管理</u></small>
	- **外部样式表(链入式)**
		- 单独制作一个`css`文件 ,然后将`css`引入`html`页面
		- 在`html`页面使用`<link rel="stylesheet" href="css文件路径">`的方式引入css配置文件
## **Emmet语法**
- `HTML`快速生成
	- 标签直接输入标签名后tab即可,如`div`后`tab`,可直接生成`<div></div>
	- 标签后添加`*`＋`数字`则可以快速生成多个,如`div*3`可生成3个`div`
	- 父子级关系,可以直接用`>`,比如`ui>li`
	- 兄弟级关系,可以用加号`+`,例如`div + p`
	- 如果生成有类名字或者ID名字的
		- 直接写`.demo`,对应默认生成`<div class="demo"`
		- 直接写`#demo`,对应默认生成`<div id="demo">`
		- 也可以使用`p.one`,则会生成 `<p class="one"`
	- 如果想要生成有顺序的,`.demo$5`会生成从`<div class="demo">`一直到`<div class="demo5">`
	- 想要在生成标签内写内容可以直接使用`{}`,`div{demo这是一个demo}`会生成`<div>demo这是一个demo</div>`
- `CSS`快速生成
	- `text-align: center;`可以简写为`tac`,为各个单词首字母
	- `text-indent: 2em;`可以简写为`ti2em`
	- `width: 100px`=`w100`
	- `height: 20px`=`h20`
## 元素的显示模式
- 就是元素<标签>以什么方式显示
	- 块元素
		- `独占一行` `高度\宽度\内外\边距可修改` `默认与父级宽度一致` `可以内置其他元素` `文字类标签不允许放置块级元素`
	- 行内元素
		- `一行多个` `高宽无法直接修改` `默认宽度就是内容宽度` `只能容纳文字和行内元素`
			- <i>链接内无法再放链接,可以把链接转换为块级元素</i>
	- 行内块元素
		- 如 `<img />` `<input />` `<td>`等元素,同时具有`块元素`和`行内元素`的特点
			- `一行可显多个` `中间会有空隙` `默认宽度为内容的宽度` `宽高\内外边距都可修改`
- 元素模式转换
	- *`display:` 
		- `inline` 行内元素
		- *`block` 块级元素
		- *`inline-block` 行内块元素
# 文字居中
- 行高设置为盒子元素高度即可<sup>行高是包含文字本身高度的</sup>

## CSS背景
- 背景颜色`background-color`
	- 可以设置透明`transparent` 或者颜色`'color'`属性
- *背景图片*`background-image`
	1. 和插入图片相比,好控制位置
		- `background-image:url(#)`
		- `none`值则没有备件图片
	2. 图片平铺`background-repeat`
		- 默认平铺
		- `repeat` `no-repeat` `repeat-x` `repeat-y`
	3. *图片位置`background-position`*
		- `background-position: x y`
		- `x` `y` 可以用`值`确认精确位置,必须先`x`位置再`y`位置,也可也指令某一个`值`为方位名词
		- 也可以用 `top` `center` `bottom` `left` `center` `right`方位名词
	4. 图像固定`background-attachment`
		- `scroll`:滚动
		- `fixed`:固定
- 背景复合写法:
	- `background:颜色 图片地址 平铺 是否滚动 位置`
	- `background:white url(#) no-repeat fixed top`
- *背景颜色半透明*
	- `background: rgba(0,0,0,0.3)`<sup>设置alpha不透明度</sup>
	- 只更改背景色,不调整元素中的内容
## 三大特性
- 层叠行
	- 样式冲突的情况下,多个样式按照顺序选择最后一个值
	- 样式不冲突的不会层叠,直接多个样式同时执行
- 继承性
	- 子标签会继承父标签的某些样式: `字号` `字符大小` `字体风格` `行高` `行间距` `等
	- 可以通过这个特性,直接修改`body`样式,达到整个页面`文字样式`统一
- 优先级
	- 指定多个选择器
		- 选择器相同,样式层叠
		- 选择器不同,根据选择器权重
			- `!important重要的` > `行内样式 style=""` > `ID选择器` > `类选择器,伪类选择器` > `元素选择器` > `继承或者*`
	- *复合选择器会有权重叠加*
		- 选择更加精确会有更大的权重 `div ul li` > `ul li` > `li`
		- *继承的权重为`0`!!!*
## 盒子模型<sup>利用盒子摆样式</sup>
1. 分析并准备好网页元素
2. 利用CSS设置号每个盒子的样式,摆放到相应位置
3. 填充盒子中的内容
- 组成部分
	- `border-` 边框
		- `width` :粗细,单位 `px`
		- `style` :样式
			- `None`无
			- `hidden`隐藏
			- *`dotted`点线*
			- *`dashed`虚线*
			- *`solid`实线*
			- `double`双实线,两台先与其间隔的和等于指定的`border-width`
			- `groove`根据`border-color`值画凹槽
			- `ridge`根据~画菱形边框
			- `inset`根据~画3D凹边
			- `outset`根据~画3D凸边
		- `color`: 颜色
		- 一般写为: `border : border-width border-style border-color`
		- `border: 25px solid black`没有顺序要求
		- `collapse` : 控制绘制表格的边框`collapse`<sup>合并</sup>
		- *使用外边框,将会将盒子的空间扩展
	- `content` 内容
		- `padding-` 内容和盒边距
			- `top`:`20px` 顶部距离边框20像素
			- `left` :`20px` 左侧距离边框20像素
			- `bottom`:`20px` 底部距离边框20像素
			- `right`:`20px` 右侧距离边框20像素
			- `padding:'上' '下'` `padding:10px 10px`
			- `padding : 上 左右 下` `padding:10px 5px 10px`
			- `padding: '上' '右' '下' '左'` `padding: 10px 5px 10px 5px`
-  `padding`内边距
	- 如果盒子本身没有指定宽高,此时`Padding`的值则不会撑开盒子大小
- `margin` 外边距
	- 盒与盒的间距
		- *以上内外边距二级参数均为`left` `right` `top` `bottom`*
		- `margin: 5px 10px 15px 20px;` 复写顺序为 `上右下左`
	- 外边距可以使盒子`水平居中`
		- **只能给块元素使用**
		- *其余元素需要给父元素添加 `text-align:center` 来达成居中*
		1. 盒子必须指定的宽度`width`
		2. 左右边距必须是`auto` `默认`
			1. 常用居中设置 `margin: 0 auto;`
	- 嵌套元素的塌陷问题
		- *`嵌套`的`块元素`,`父子同时`有`上外边距`时,会`导致父元素``上外边距塌陷`*
		1. 为父元素定义上边框 
			- `border`: `1px` `solid` `transparent;`使用``transparent`添加一个透明边框
			- 会导致此盒子多出像素
		2. 为父元素定义上内边距
			- `padding: 1px` 或者 `padding-top:1px`
			- 会导致此盒子多出像素
		3. 为父元素添加 *`overflow:hidden`
			- 此方���不会导致盒子有大小变化
## 清除内外边距
- 每个不同的元素都带了不同的内外边距
- #必须写**在 `style` 中使用 `*{padding:0; margin:0;}` 来清除所有默认边框**
## 圆角边框
- `border-radius`:`length`值为半径,可以是 `值` 也可以是`百分比`
- 圆形:正方形元素,把这个`值`设置为边长的一半
	- 简写规则:
		- 4个值:`border:左上 右上 右下 左下` 值与上方规则一致
		- 2个值: `border:左上 右上`会按照对角线生成圆角
		- 指定某一个角,`border-top-left`指定左上角
## 盒子阴影
- `box-shadow` :
	- *`h-shadow` :水平阴影的位置.允许负数*
	- *`v-shadow`:垂直阴影的位置.允许负数*
	- `blur`:模糊距离
	- `spread`:阴影的大小
	- `color`:阴影颜色
	- `inset`:内部阴影
		- <i>阴影不影响盒子像素大小</i>
## 文字阴影
- `text-shadow`:
	- *`h-shadow` :水平阴影的位置.允许负数*
	- *`v-shadow`:垂直阴影的位置.允许负数*
	- `blur`:模糊距离
	- color`:阴影颜色
## **CSS浮动**
- 属性:
	1. 可以改变标签默认的排列模式
	2. 可以让多个块级元素同行显示
	3. 竖向排列基本都是默认标签排列,`浮动`基本用于横向排列
	4. 贴近到相近元素的边缘
- `load` : `none` `left` `right` 对应 `不浮动` `左浮动` `右浮动`
- **特性**
	1. *浮动元素会脱离标准流*
		- *浮动的盒子**不再保留**原先的位置*
		- 原本的位置会被相邻标签元素替代
		- 如果父元素无法包含浮动元素,剩下的元素会另起一行
	2. 浮动元素会具有行内块元素的特性
	3. `浮动元素`经常`和``标准流``父级`搭配使用
		- 为了约束浮动的元素,先采用标准流父级排列上下,在用浮动排列左右
- 注意:同一个方块中的元素,只要有一个标签浮动,那都需要浮动,不然会出问题
	- 浮动的盒子指挥影响后面代码的标准流,不会影响到前面的标准流
- *清除浮动*
	1. 本质是为了清除浮动所带来的其他影响
	2. 如果父盒子本身有高度就不需要清除浮动
	3. *清除浮动之后,父级就会根据子级的高度自动调整高度*
	- `clear:`
		1. `left`:清除左侧
		2. `right`:清除右侧
		3. *`both`:都清除*
- 如何使用:
	1. 额外标签法称之为隔墙法,是W3C推荐的做法
		1. 在浮动标签的末尾添加一个空标签
			```css
			<div style=" clear:both" > </div>
			/*或者*/
			<br />
			/*只要是空标签皆可*/
			```
		2. 优点:通俗易懂,书写简单.
		3. 缺点:添加许多无意义标签,结构差
		4. 要求添加的空元素必须是一个块级元素
	2. *父级添加overflow属性*
		1. 添加`overflow`元素,属性值设置为 `hidden` `auto` `scrll`皆可
			1. `auto` 自动
			2. `hidden` 删除浮动,无法查看溢出部分
			3. `scrll` 删除浮动,显示拖动条
		2. 优点:代码简洁
		3. 缺点:无法显示出溢出的部分
	3. *父级添加after伪元素*
		1. `:after`
			```css
			.clearfix:after{
				content:"";
				display:block;
				height:0;
				clear:both;
				visibolity:hidden;
			}
			.clearfix{ /* IE6 IE8专用*/
			*zoom: 1;
			}
			```
	4. *父级添加双伪元素*
		```css
		.clearfix:before, .clearfix:after {
			content:"";
			display:table;
			}
		.clearfix:after{
			clear:both;
			}
		.clearfix {
			*zoom:1;*
			}
		```
## CSS书写顺序
1. 布局定位: `display` `position` `float` `clar` `visibility` `overflow` (建议display第一个写,关系到整个页面的模式)
2. 自身属性: `width` `height` `margin` `padding` `border` `background`
3. 文本属性: `color` `font` `text-decoration` `text-align` `vertical-align` `white-space` `break-word`
4. 其他属性:  `content` `cursor` `border-radius` `box-shadow` `text-shadow` `background:linear-geadient...`
- 数学顺序: `整体布局` `元素自身属性` `元素内文本属性` `美化属性`


