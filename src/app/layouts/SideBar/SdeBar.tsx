import {Search, House, FolderKanban, Database, Workflow, Settings, Terminal, Plus, PanelLeftClose, MoreHorizontal} from "lucide-react";
import styles from "./SideBar.module.css";

interface SideBarProps {activeSection: string, setActiveSection: (section: string) => void;}
function SideBar({activeSection, setActiveSection}: SideBarProps) {
    return (
        <div className={styles.sidebar}>
            <div className={styles.navigation}>
                <button className={`${styles.navButton} ${activeSection === "home" ? styles.active : ""}`} title="Home" onClick={() =>  setActiveSection("home")}>
                    <House />
                </button>
                <button className={`${styles.navButton} ${activeSection === "projects" ? styles.active : ""}`} title="Projects" onClick={() =>  setActiveSection("projects")}>
                    <FolderKanban />
                </button>
                <button className={`${styles.navButton} ${activeSection === "datasets" ? styles.active : ""}`} title="Datasets" onClick={() =>  setActiveSection("datasets")}>
                    <Database />
                </button>
                <button className={`${styles.navButton} ${activeSection === "workflows" ? styles.active : ""}`} title="Workflows" onClick={() =>  setActiveSection("workflows")}>
                    <Workflow />
                </button>
                <button className={`${styles.navButton} ${activeSection === "settings" ? styles.active : ""}`} title="Settings" onClick={() =>  setActiveSection("settings")}>
                    <Settings />
                </button>
                <button className={`${styles.navButton} ${activeSection === "terminal" ? styles.active : ""}`} title="Terminal" onClick={() =>  setActiveSection("terminal")}>
                    <Terminal />
                </button>
                <div className={styles.profile}>
                    <button title="User profile">AK</button>
                </div>
            </div>

            <div className={styles.contextSidebar}>
                <div className={styles.header}>
                    <h2 className={styles.logo}>BioAgent</h2>
                    <div className={styles.headerActions}>
                        <button className={styles.iconButton} title="Search">
                            <Search />
                        </button>
                        <button className={styles.iconButton} title="Collapse sidebar">
                            <PanelLeftClose />
                        </button>
                    </div>
                </div>
                <button className={styles.newChat}>
                    <Plus /><span>New Chat</span>
                </button>
                <div className={styles.conversations}>
                    <p className={styles.sectionTitle}>Conversations</p>
                    <div className={styles.conversationList}>
                        {Array.from({ length: 6 }, (_, index) => (
                            <div className={styles.conversation} key={index}>
                                <button className={styles.chatTitle}>
                                    Chat title {index + 1}
                                </button>
                                <button className={styles.moreButton}>
                                    <MoreHorizontal />
                                </button>
                            </div>
                        ))}
                    </div>
                </div>
            </div>
        </div>
    );
}

export default SideBar;
