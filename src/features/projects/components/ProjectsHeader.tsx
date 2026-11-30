
import { Search, Plus } from "lucide-react";
import styles from "./ProjectsHeader.module.css";

interface ProjectsHeaderProps {
    onSearch: (value: string) => void;
    onCreate: () => void;
}

function ProjectsHeader({ onSearch, onCreate }: ProjectsHeaderProps) {
    return (
        <header className={styles.header}>
            <h1 className={styles.title}>Projects</h1>

            <div className={styles.headerActions}>
                <div className={styles.searchBox}>
                    <Search size={15} strokeWidth={1.7} />

                    <input
                        type="text"
                        placeholder="Search projects"
                        aria-label="Search projects"
                        onChange={(event) => onSearch(event.target.value)}
                    />
                </div>

                <button
                    type="button"
                    className={styles.createButton}
                    onClick={onCreate}
                >
                    <Plus size={16} />
                    <span>Create</span>
                </button>
            </div>
        </header>
    );
}

export default ProjectsHeader;
