# Flowchart Collection – Unit 3
(Mermaid diagrams – they render automatically on GitHub.)

## 1. Student Registration
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll, name, dept, marks, attendance/]
    B --> C{Roll valid and unique?}
    C -- No --> E[/Show error/]
    C -- Yes --> D{All marks 0-100?}
    D -- No --> E
    D -- Yes --> F{Attendance valid?}
    F -- No --> E
    F -- Yes --> G[Create record in memory]
    G --> H[Append row to CSV]
    H --> I[/Show success/]
    E --> Z([Back to menu])
    I --> Z
```

## 2. Student Search
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll number/]
    B --> C{Valid whole number?}
    C -- No --> E[/Invalid roll error/]
    C -- Yes --> D{Roll in records?}
    D -- No --> F[/Student not found/]
    D -- Yes --> G[/Display record/]
    E --> Z([Menu])
    F --> Z
    G --> Z
```

## 3. Update Record
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll/]
    B --> C{Student exists?}
    C -- No --> X[/Error/] --> Z([Menu])
    C -- Yes --> D[/Read new values - blank keeps old/]
    D --> E{New values valid?}
    E -- No --> X
    E -- Yes --> F[Apply changes]
    F --> G[Save all records to CSV]
    G --> H[/Show updated/] --> Z
```

## 4. Delete Record
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll/]
    B --> C{Student exists?}
    C -- No --> X[/Error/] --> Z([Menu])
    C -- Yes --> D[Remove from records]
    D --> E[Save all records to CSV]
    E --> F[/Confirm deletion/] --> Z
```

## 5. Save Data
```mermaid
flowchart TD
    A([Start]) --> B[Create data folder if missing]
    B --> C[Open CSV for writing]
    C --> D[Write header]
    D --> E{More records?}
    E -- Yes --> F[Write next row sorted by roll] --> E
    E -- No --> G[Close file] --> H([End])
```

## 6. Load Data
```mermaid
flowchart TD
    A([Start]) --> B{File exists?}
    B -- No --> C[Create empty file with header] --> R[Return empty records]
    B -- Yes --> D[Open CSV]
    D --> E{More rows?}
    E -- No --> R2[Return records and skipped list] --> Z([End])
    E -- Yes --> F{Row valid?}
    F -- Yes --> G[Add to records] --> E
    F -- No --> H[Record skipped line number] --> E
    R --> Z
```

## 7. Generate Report Card
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll/]
    B --> C{Student found?}
    C -- No --> X[/Error/] --> Z([Menu])
    C -- Yes --> D[Average = sum / len]
    D --> E[Grade from average]
    E --> F[Attendance % = attended / total x 100]
    F --> G{avg>=50 and min>=35?}
    G -- Yes --> H[Result PASS]
    G -- No --> I[Result FAIL]
    H --> J[Build report text]
    I --> J
    J --> K[/Display and save to reports folder/] --> Z
```
