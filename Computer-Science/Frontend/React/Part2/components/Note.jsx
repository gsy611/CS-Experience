//接受一条笔记，负责显示这条笔记
const Note = ({ note }) => {
    return (
        <li>
            {note.content}
        </li>
    )
}
export default Note
