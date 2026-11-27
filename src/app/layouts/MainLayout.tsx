import styles from './MainLayout.module.css'
import SideBar from './SideBar/SdeBar'


function MainLayout(){
    return(
        <div className={styles.AppLayout}>
            <aside className={styles.SideBar}>
                <SideBar/>
            </aside>
            <main className={styles.Main}>
                This will be the main  layouts
            </main>
        </div>
    )
}

export default MainLayout