---
title: "HTML学习"
published: 2026-04-08
category: "前端学习"
lang: "zh"
draft: false
tags:
  - "前端基础"
  - "HTML"
series: "前端开发"
description: "早期 HTML 基础标签与文档结构学习笔记，记录常用标签语法与页面骨架，归档备查。"
legacyNote: true
---

## -语法规范
### 兄弟标签
```html
1.
<html>
	<head> </head>
	<body> </body>
</html>
2.
<html>
	<title> </title>
</html>
### 单标签
<br />
```
***
## -基本结构
```html
<html> <!根标签>
	<head> <!头标签>
		<title></title> <!标题>
	</head>
	<body> <!主体>
		Test,Test1,Test2
	</body>
</html>
```
- 案例
```html
<html>
    <head>
        <title>第一个页面</title>
    </head>
    <body>
        我要发财!我要发财!我要发财!
    </body>
</html>
```
***
- VSCode常用的插件
    `Chinese (Simplified)`  汉化
    `Auto Rename Tag`
    `One Dark Pro`   颜色主题
    `格式化代码`（vscode系统自带）
    `open in browser`   浏览器预览页面
    `Live Server`   实时预览（推荐）
    `vscode-icons`   设置文件图标主题
    `Easy LESS ``  编译less文件
    `会了吧`   学习单词插件
***
## -网页开发工具
- 骨架代码含义
	`<!DOCTYPE>声明标签`:<u>文档类型申明,告诉浏览器HTML的版本.必须位于代码头部</u>
	`lang 语言`:<u>定义当前网站所属语言</u>
	`charset 字符集`:<u>存储字符编码,大部分为UTF-8,基本包含所有主要字符</u>
***
## -HTML常用标签
- 标题标签
	- `<h1>-<h6>`:<u>标题标签,1~6 </u>
	- `<p></p>`:<u>段落标签,每一个标签中为单独一段落</u>
	- `<br />`:<u>换行标签,打断当前格式立即换行</u>
- 格式化标签
	- `<strong></strong>`<b></b>:<b>加粗</b>`<b></b>`
	- `<ins></ins>`:<u>下划线</u>`<u></u>`
	- `<em></em>`:<em>倾斜</em>  `<i></i>`
	- `<del></del>`:<del>删除线</del> `<s></s>`
	- `<mark></mark>`:高亮
	- `<small></small>`:小号文字
	- `<sup>sup</sup>`:上标文本
	- `<sub>sub</sub>`:下标文本
	- `<br>`:抬行
	- `<hr>`:分割线
- 容器标签
	- `<div></div>`:一行只能放一个
	- `<span></span>`:一行可以放多个
- <b>图像标签</b>
	- `<img src="url">`:单标签,指定图片的路径
		- `src`:图片路径
		- `alt`:当图片无法显示,替代文字显示
		- `title`:提示文本,当光标在图片时所显示的文字
		- `width`:宽度    `height`:高度    `border`:边框粗细  
			- <s>宽高只设置一个可以避免变形</s>
			- <s>属性之间没有优先级</s>
		- `属性="值"`的格式
	- 路径
		- `相对路径`
			- 同级路径:<em>*Picture.jpg</em>
			- 下一级路径:`img\Picture.jpg`
			- 上一级路径:`..\`
		- `绝对路径`:
			- 盘符路径:`Z:\learn\HTML\img` <em>*不建议使用</em>
			- 网址路径:`https://file.ipadown.com/tophub/assets/images/sponsors/iam-jishixiezuo.jpeg`
- 超链接
	- `<a>`
		- 语法:`<a href="跳转目标" target="弹出方式">文本或者图像</a>
			- `herf`:用于指定链接url
			- `terget`:用于打开方式,`_self`为默认`_blank`为新窗口打开
		- 分类:
			- 外链:`<a href="https://www.baidu.com">百度</a>`
			- 内链:`<a href="内链HTML路径">内链跳转</a>`
			- 空链:`<a href= "#">空链接</a>
			- 下载:`<a href="路径中的文件为压缩文件">就可以直接下载</a>
	- 所有的元素都可以添加超链接
	- <b>锚点链接</b>
		- 在链接文本的href属性中,设置属性值为`#名字`的形式:
			- `<a href="#here">到这里</a>`
		- 目标标签添加id属性:
			- `<h3 id="here">就是这里</h3>`
- 注释
	- 格式:
		- `<!--这些都是注释-->`
		- `ctrl+/ `:注释快捷键
- 特殊字符
	- 空格` `:`&nbsp;`
	- 小于`<`:`&lt;`
	- 大于`>`:`&gt;`
	- 和号`&`:`&amp;`
	- 人民币`¥`:`&yen;`
	- 版权`©`:`&copy;`
	- 注册商标`®`:`&reg;`
	- 度`°`:`&deg;`
	- 正负号`±`:`&plusmn;`
	- 乘号`×`:`&times;`
	- 除号`÷`:`&divide;`
	- 平方`²`:`&sup2;`<i>(数字是几就是几次方)</i>
 - 表格标签 
	 - 案例
```html
    <table>
	    <tr>
		    <th>表头</th>
		</tr>
	        <tr>
	            <td>文字</td>
	            ...
	        </tr>
	            ...
	</table>
	```
------------
- 表格属性

| 属性名              | 属性值                     | 描述                   |
| ---------------- | ----------------------- | -------------------- |
| align            | `left` `center` `right` | 表格与周围元素对齐方式          |
| border           | 1或者""                   | 表格边框,`"""`为默认,表示没有边框 |
| cellpadding      | 像素大小                    | 内容与单元格边距,默认1px       |
| cellspacing      | 像素大小                    | 单元格间距默认2px           |
| `width` `height` | 像素大小或百分比                | 表格`宽度` `高度`          |
- 合并单元格
	- `rowspan`跨行,<s>上下合并为行</s>
	- `colspan`跨列,<s>左右合并为列</s>
		- <i>以最`左上`为基准</i>
	- <i>合并后按需删除多余单元格</i>
## 列表
- **无序列表:
	- 各项都是同级的,且`<ul>`中只能包含`<li>`标签,`<li>`中可以包含所有标签
	- <s>无序列表都带有自己固有的样式,一般会用CSS修改</s>
	```html
	<ul>
		<li>列表1</li>
		<li>列表2</li>
		<li>列表3</li>
		...
	</ul>
```
- 有序列表:
	- 按序号排序,且`<ol>`中只能包含`<li>`标签,`<li>`中可以包含所有标签
	- <s>有序列表都带有自己固有的样式,一般会用CSS修改</s>
	```html
<ol>
	<li>list1<li>
	<li>list2<li>
	<li>list3<li>
	<li>list4<li>
	...	
</ol>
```
- **自定义列表:
	- 主要用于解释说明,一般一个`<dt></dt>`,包含多个`<dd></dd>`进行解释说明
	- `<dl>`中只能包含`<dt>` `<dd>`,在`<dt>` `<dd>`中可以包含所有标签
	```html
	<dl>
	        <dt><h4>关注我们</h4></dt>
	        <dd>QQ:965704308@qq.com</dd>
	        <dd>Github:whr2211204@outlook.com</dd>
	        <dd>Mail:echohaoran@gmail.com</dd>
		....
	</dl>
```
<sup> 以上列表均在HTML完成后在CSS中制作样式</sup>

## 表单
- 用途:
	- 收集用户信息
- 组成:
	- 表单域
	- 表单控件(表单元素)
	- 提示信息
<!-- 图片已丢失: Pasted image 20250525213753.png -->
- 案例
	- `<form>`:用于定义表单域
		- `<action>`:指定URL地址
		- `<method>`:用于设置表单数据提交方式<sup>get或者post</sup>
		```html
<form action="url地址" method="提交方式" name="表单域名称"> 
	元素控件
</form>
```
- 表单元素
	- `input`:`<input type="属性" />`用于输入用户信息 <sup>(这是一个单标签)</sup>
		- `type`的属性值对应的含义
			- `button`:可点击按钮(多数情况下，用于通过JavaScript启动脚本)
			- `checkbox`:复选框
			- `file`:输入字段和"浏览"按钮，供文件上传
			- `hidden`:隐藏的输入字段
			- `image`:图像形式的提交按钮
			- `password`:密码字段,该字段中的字符被掩码
			- `radio`:单选按钮
			- `reset`:重置按钮
			- `submit`:提交,把表单数据发送到服务器
			- `text`:单行的输入字段，可输入文本,默认宽度20个字符
				- `name`:自定义input元素的名称
				- `value`:自定义input元素的值
					- `name`和`value`是每个表单元素都有的属性值,主要用于后台数据.
					- `name`表单元素的名字,要求`单选按钮` `复选框` 都要有相同的`name值`
				- `checked`:规定这个input元素在首次加载时选中
				- `maxlength`:规定输入字符最大长度<sup>(正整数)</sup>
		- `placeholder`=`"password"`:以透明提示的方式显示
		```html
    <form action="demo.php" method="POST" name="name1">
        <!--文本框 用于输入可见文字 -->
        用户名:<input type="text" name="username" value="请输入用户名" maxlength="6">
        <br><br>
        
        <!-- 密码框 无法看见键入的文字 -->
        密码:<input type="password" name="password" value="请输入密码">
        <br><br>
        
        <!-- 单选按钮,可以实现多选 -->
         <!-- name是元素名,同名称同时只能包含一个结果,从而 实现多选1 -->
          <!-- 单选和复选都可以设置checked,当页面打开时自动选中 -->
        性别:男<input type="radio" name="sex" value="男" checked="checked">
        女<input type="radio" name="sex" value="女">
        保密<input type="radio" name="sex" value="保密">
        <br><br>

        <!-- 多选按钮 -->
        爱好:唱歌<input type="checkbox" name="hobbit" value="唱歌" checked="checked"> 跳舞<input type="checkbox" name="hobbit" value="跳舞"> RAP<input type="checkbox" name="hobbit" value="RAP" checked="checked"> 篮球<input type="checkbox" name="hobbit" value="篮球">
	<br><br>

        <!-- 普通按钮 -->
         <input type="button" value="获取验证">
        <br><br>
        
	        <!-- 还原表单中的值为默认 -->
        <input type="reset" value="重新填写">
        <br><br>

        <!-- 将表单中的元素值上传至服务器 -->
        <input type="submit" value="确认提交">
	<br><br>

          <!-- 文件域 上传文件使用 -->
         上传头像:<input type="file">
    </form>```
		- `<lable>`:
			- 绑定表单元素,点击`<lable>`中的文字也能实现焦点选中
			```html
		<lable for="sex">男</lable>
		<input type="radio" name="sex" id="sex" />
```
			- `lable`中的`for`与`input`中的`id`属性为对应关系

	- `select`下拉表单元素
		```html
			<select>
				<option>option1</option>
				<option selected="selected">option2</option>
				<!---以上为默认显示选项--->
				<option>option3</option>
				...
			</select>
```
		- `<select>`下至少包含两个`<option>`
		- 可以在`<option>`中定义一个`<selected="selected">`,即为默认选项
	- `textarea`:文本域元素
		```html
			<!---rows显示的行数,cols每行字数--->
			<!---实际开发不会使用,都是采用CSS进行窗口设置)--->
			<textarea rows="3" cols="20">
			文本内容
			</textarea>
		```