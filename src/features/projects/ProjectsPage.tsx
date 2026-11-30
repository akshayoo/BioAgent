
import { useState } from "react";
import ProjectsHeader from "./components/ProjectsHeader";
import ProjectList from "./components/ProjectList";
import CreateProjectModal from "./modals/CreateProjectModal";
import styles from "./ProjectsPage.module.css";

export interface Project {
    id: number;
    name: string;
    description: string;
    updated: string;
    pinned: boolean;
}

function ProjectsPage() {
    const [projects, setProjects] = useState<Project[]>([
        {
            id: 1,
            name: "CarryTech",
            description: "Research project",
            updated: "1w",
            pinned: false,
        },
    ]);

    const [searchQuery, setSearchQuery] = useState("");
    const [isCreateModalOpen, setIsCreateModalOpen] = useState(false);

    function handleCreateProject(name: string, description: string) {
        const newProject: Project = {
            id: Date.now(),
            name,
            description,
            updated: "Just now",
            pinned: false,
        };

        setProjects((currentProjects) => [
            newProject,
            ...currentProjects,
        ]);

        setIsCreateModalOpen(false);
    }

    function handleTogglePin(id: number) {
        setProjects((currentProjects) =>
            currentProjects.map((project) =>
                project.id === id
                    ? { ...project, pinned: !project.pinned }
                    : project
            )
        );
    }

    const filteredProjects = projects.filter((project) =>
        project.name.toLowerCase().includes(searchQuery.toLowerCase())
    );

    return (
        <div className={styles.projectsPage}>
            <div className={styles.projectsContainer}>
                <ProjectsHeader
                    onSearch={setSearchQuery}
                    onCreate={() => setIsCreateModalOpen(true)}
                />

                <ProjectList
                    projects={filteredProjects}
                    onTogglePin={handleTogglePin}
                />
            </div>

            <CreateProjectModal
                isOpen={isCreateModalOpen}
                onClose={() => setIsCreateModalOpen(false)}
                onCreate={handleCreateProject}
            />
        </div>
    );
}

export default ProjectsPage;
