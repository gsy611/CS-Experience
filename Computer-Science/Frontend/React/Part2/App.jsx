//管理页面结构，遍历笔记数组，调用Note组件
import { useState } from 'react'//useState 是 React 提供的一个 Hook,让React组件能够保存数据，并在数据变化时更新页面
import Note from'./components/Note'
const App=(props)=>{
    const [notes,setNotes]=useState(props.notes)//负责保存所有笔记。
    const [newNote,setNewNote]=useState(' ')//负责保存用户正在输入的新笔记内容
    const [showAll,setShowAll]=useState(true)//负责控制显示全部笔记，还是只显示重要笔记
    const addNote=(event)=>{//增加一个HTML表单
        event.preventDefault()
        const noteObject={
            content:newNote,
            important:Math.random()<0.5,
            id:String(notes.length+1),
        }
        setNotes(notes.concat(noteObject))//concat() 是 JavaScript 数组的方法，它的作用是把另一个元素或数组连接到当前数组，并返回一个新数组。
        setNewNote('')
    }
    const handleNoteChange=(event)=>{
        console.log(event.target.value)
        setNewNote(event.target.value)
    }
    const notesToShow=showAll
        ? notes
        : notes.filter(note=>note.important===true)
    return (
        <div>
            <h1>Notes</h1>
            <div>
                <button onClick={()=>setShowAll(!showAll)}>
                    show {showAll ? 'important' : 'all' }
                </button>
            </div>
            <ul>
                {notesToShow.map(note=>
                  <Note key={note.id} note={note} />
                )}
            </ul>
            <from onSubmit={addNote}>
                <input 
                  value={newNote} 
                  onChange={handleNoteChange}
                />
                <button type="submit">save</button>
            </from>
        </div>
    )
}
export default App