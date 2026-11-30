
import { useState } from "react";
import { X, FolderPlus } from "lucide-react";
import styles from "./CreateProjectModal.module.css";

interface CreateProjectModalProps {
    isOpen: boolean;
    onClose: () => void;
    onCreate: (name: string, description: string) => void;
}

function CreateProjectModal({
    isOpen,
    onClose,
    onCreate,
}: CreateProjectModalProps) {
    const [projectName, setProjectName] = useState("");
    const [description, setDescription] = useState("");

    if (!isOpen) return null;

    function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault();

        const trimmedName = projectName.trim();

        if (!trimmedName) return;

        onCreate(trimmedName, description.trim());

        setProjectName("");
        setDescription("");
    }

    function handleClose() {
        setProjectName("");
        setDescription("");
        onClose();
    }

    return (
        <div className={styles.overlay} onMouseDown={handleClose}>
            <div
                className={styles.modal}
                role="dialog"
                aria-modal="true"
                aria-labelledby="create-project-title"
                onMouseDown={(event) => event.stopPropagation()}
            >
                <div className={styles.modalHeader}>
                    <div className={styles.heading}>
                        <div className={styles.iconContainer}>
                            <FolderPlus size={19} />
                        </div>

                        <div>
                            <h2 id="create-project-title">Create project</h2>
                            <p>Create a new workspace for your research.</p>
                        </div>
                    </div>

                    <button
                        type="button"
                        className={styles.closeButton}
                        onClick={handleClose}
                        aria-label="Close dialog"
                    >
                        <X size={18} />
                    </button>
                </div>

                <form onSubmit={handleSubmit}>
                    <div className={styles.formBody}>
                        <div className={styles.formGroup}>
                            <label htmlFor="projectName">
                                Project name <span>*</span>
                            </label>

                            <input
                                id="projectName"
                                type="text"
                                placeholder="e.g. RNA-seq Analysis"
                                value={projectName}
                                onChange={(event) =>
                                    setProjectName(event.target.value)
                                }
                                maxLength={100}
                                autoFocus
                                required
                            />
                        </div>

                        <div className={styles.formGroup}>
                            <label htmlFor="projectDescription">
                                Description <span className={styles.optional}>
                                    Optional
                                </span>
                            </label>

                            <textarea
                                id="projectDescription"
                                placeholder="Describe what this project is about..."
                                value={description}
                                onChange={(event) =>
                                    setDescription(event.target.value)
                                }
                                rows={3}
                                maxLength={500}
                            />
                        </div>
                    </div>

                    <div className={styles.modalFooter}>
                        <button
                            type="button"
                            className={styles.cancelButton}
                            onClick={handleClose}
                        >
                            Cancel
                        </button>

                        <button
                            type="submit"
                            className={styles.createButton}
                            disabled={!projectName.trim()}
                        >
                            Create project
                        </button>
                    </div>
                </form>
            </div>
        </div>
    );
}

export default CreateProjectModal;
