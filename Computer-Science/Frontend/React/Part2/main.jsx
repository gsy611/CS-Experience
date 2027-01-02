//启动React,把数据传递给 App。
import ReactDOM from 'react-dom/client'
import App from"./App"
const notes=[//创建 notes 数组
    {
        id:1,
        content:'HTML is easy',
        important:true
    },
    {
        id:2,
        content:'Browser can execute only JavaScript',
        important:false
    },
    {
        id: 3,
        content: 'GET and POST are the most important methods of HTTP protocol',
        important: true
    }
]
ReactDOM.createRoot(document.getElementById('root')).render(//先根据 HTML 元素的 id 找到对应元素，再创建一个 React Root，最后将 React 组件渲染到刚才创建的 Root 中
    <App notes={notes} />
)