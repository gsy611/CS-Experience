/* 负责定义一个可以重复使用的组件，接收数据并显示问候语 */
const Hello=(props)=>{//Props是React中父组件传递给子组件的数据
    console.log(props)//把props输出到浏览器控制台
    return (//返回内容，在React函数组件中，通常返回JSX，用来描述网页应该显示什么内容
        <div>
          <p>
             Hello {props.name},you are {props.age} years old
             </p>
        </div>
    )//JSX 使用 {} 来执行 JavaScript 表达式。，{props.name}表示props对象中的name属性
}
/* 定义父组件 */
const App=()=>{
    const name='Peter'//定义两个常量
    const age=10
    return (
        <div>
          <h1>Greetings</h1>
          <Hello name="Maya" age={26+10} /> //这里不是普通的HTML标签,而是在JSX中使用React组件
          <Hello name={name} age={age} />
        </div>
    )
}