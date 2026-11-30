import { useState, useRef } from 'react'
import styles from './MainLayout.module.css'
import SideBar from './SideBar/SdeBar'
import WelcomeScreen from '../../features/chat/WelcomeScreen'
import ProjectsPage from "../../features/projects/ProjectsPage";
import DatasetsPage from "../../features/datasets/DatasetsPage";


function MainLayout(){

    const [sideBarWidth, setSideBarWidth] = useState(304)
    const [isDragging, setIsDragging] = useState(false)
    const [activeSection, setActiveSection] = useState("home")
    let startDrag = useRef(0)
    let barWidth = useRef(304)
    

    function pointerHandle(event : React.PointerEvent){
        setIsDragging(true)
        startDrag.current = event.clientX
        barWidth.current = sideBarWidth
        event.currentTarget.setPointerCapture(event.pointerId);
    }

    function pointerMoveHandle(event: React.PointerEvent){
        if(isDragging){
            const newWidth = barWidth.current + (event.clientX - startDrag.current)
            const limitedWidth = Math.max(264, Math.min(newWidth, 520));
            setSideBarWidth(limitedWidth)
        }
    }

    function pointerUpHandle() {
        setIsDragging(false)
    }

    return(
        <div className={styles.AppLayout}>
            <aside className={styles.SideBar} style={{width : sideBarWidth}}>
                <SideBar activeSection={activeSection} setActiveSection={setActiveSection}/>
            </aside>
            <button className={styles.DragSideBarBtn} type="button" onPointerDown={pointerHandle} onPointerMove={pointerMoveHandle} onPointerUp={pointerUpHandle}>
                |
            </button>
            <main className={styles.Main}>
                {activeSection === "home"? <WelcomeScreen/>:
                activeSection === "projects" ? <ProjectsPage/>:
                activeSection === "datasets" ? <DatasetsPage/>:
                <div>Not Set</div>}
            </main>
        </div>
    )
}

export default MainLayout