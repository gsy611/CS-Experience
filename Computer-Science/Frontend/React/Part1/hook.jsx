import {useState} from 'react'//从React库中引入useState,useState用于在函数组件中保存和管理状态
const App=()=>{
    const [counter,setCounter]=useState(0)//counter：当前 State 的值，setCounter:更新 State 的函数
    const increaseByOne=() => setCounter(counter + 1)
    const setToZero=() => setCounter(0)
    setTimeout(//定时器
        ()=>setCounter(counter+1),
        1000
    )
    console.log('rendering...',counter)//在浏览器 Console 打印当前 counter 的值。
    return (
        <div>
            <Display counter={counter}/>
            <button onClick={increaseByOne} text='plus'/>//增加一个按钮,只有当用户点击按钮时,才会调用setCounter函数
            <button onClick={setToZero} text='zero'/>//增加一个按钮
        </div>
    )
}
export default App