let counter=1//创建变量，之后可以修改
const root=
ReactDOM.createRoot(document.getElementById('root'))//创建一个ReactRoot,告诉Rreact我要在这个HTML元素里面管理和渲染React组件
const refresh=()=>{
    root.render(//告诉React将指定的React元素渲染到页面上
        <App counter={counter} />//这是 JSX，表示创建一个 App 组件，并传递一个名为 counter 的 prop。
    )
}
refresh()
counter+=1
refresh()
counter+=1
refresh()