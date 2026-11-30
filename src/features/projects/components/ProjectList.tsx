
import {
    Folder,
    MoreHorizontal,
    Pin,
    SquarePen,
    ArrowDown,
} from "lucide-react";

import type { Project } from "./ProjectsPage";
import styles from "./ProjectList.module.css";

interface ProjectListProps {
    projects: Project[];
    onTogglePin: (id: number) => void;
}

function ProjectList({ projects, onTogglePin }: ProjectListProps) {
    return (
        <section className={styles.projectList}>
            <div className={styles.tableHeader}>
                <span>Name</span>

                <button type="button" className={styles.sortButton}>
                    Updated
                    <ArrowDown size={13} />
                </button>

                <span className={styles.actionsHeading}> </span>
            </div>

            {projects.length === 0 ? (
                <div className={styles.emptyState}>
                    No projects found.
                </div>
            ) : (
                projects.map((project) => (
                    <div className={styles.projectRow} key={project.id}>
                        <div className={styles.projectName}>
                            <Folder size={15} strokeWidth={1.7} />
                            <span>{project.name}</span>
                            {project.pinned && (
                                <Pin size={12} className={styles.pinnedIcon} />
                            )}
                        </div>

                        <span className={styles.updated}>
                            {project.updated}
                        </span>

                        <div className={styles.projectActions}>
                            <button
                                type="button"
                                aria-label={`More options for ${project.name}`}
                                title="More options"
                            >
                                <MoreHorizontal size={16} />
                            </button>

                            <button
                                type="button"
                                aria-label={project.pinned ? "Unpin project" : "Pin project"}
                                title={project.pinned ? "Unpin project" : "Pin project"}
                                onClick={() => onTogglePin(project.id)}
                            >
                                <Pin
                                    size={15}
                                    fill={project.pinned ? "currentColor" : "none"}
                                />
                            </button>

                            <button
                                type="button"
                                aria-label={`Edit ${project.name}`}
                                title="Edit project"
                            >
                                <SquarePen size={15} />
                            </button>
                        </div>
                    </div>
                ))
            )}
        </section>
    );
}

export default ProjectList;
