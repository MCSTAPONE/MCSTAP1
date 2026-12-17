import {
  LayoutDashboard,
  Target,
  ListChecks,
  ClipboardList,
  Workflow,
  CodeXml,
  Library,
  History,
  ChartColumn,
  ShieldCheck,
  Database,
  Server,
  Wrench,
  Network,
  GitBranch,
  FileSearch,
  Boxes,
  ArrowLeftRight,
  Waypoints,
  ScanSearch,
  BookOpen,
  TriangleAlert,
  RefreshCw,
  Sparkles,
  Layers,
  Route,
  Activity,
  FileCode,
  Link2,
  Building2,
  Gauge,
  type LucideIcon,
} from "lucide-react";

export type Destination = [string, string, LucideIcon];
export const groups: { name: string; links: Destination[] }[] = [
  {
    name: "Workspace",
    links: [
      ["/dashboard", "Dashboard", LayoutDashboard],
      ["/test-cases", "Test cases", ListChecks],
      ["/executions", "Execution history", History],
      ["/reports", "Reports", ChartColumn],
    ],
  },
  {
    name: "Planning",
    links: [
      ["/test-strategy", "Test strategy", Target],
      ["/test-plan", "Test plans", ClipboardList],
      ["/coverage-matrix", "Coverage matrix", ShieldCheck],
      ["/process-strategy", "Process strategy", Route],
      ["/business-area-governance", "Governance", Building2],
    ],
  },
  {
    name: "Automation",
    links: [
      ["/script-studio", "Script Studio", CodeXml],
      ["/flow-library", "Flow library", Workflow],
      ["/repository", "Test repository", Library],
      ["/pm", "Plant maintenance", Wrench],
      ["/test-scripts", "Test scripts", FileCode],
    ],
  },
  {
    name: "Data & systems",
    links: [
      ["/tdc", "Test data (TDC)", Database],
      ["/sdc", "System data (SDC)", Server],
      ["/Coverage", "Coverage dashboard", Gauge],
      ["/risk", "Risk assessment", TriangleAlert],
    ],
  },
  {
    name: "BW & analytics",
    links: [
      ["/bw_repository_explorer", "BW repository", Boxes],
      ["/bw_metadata_sync", "Metadata sync", RefreshCw],
      ["/bw_infoobjects", "InfoObjects", Layers],
      ["/bw_queries", "Queries", FileSearch],
      ["/bw_relationships", "Relationships", Link2],
      ["/bw_physical_lineage", "Physical lineage", GitBranch],
      ["/bw-dependency", "Dependencies", Network],
      ["/bw_dependency_explorer", "Dependency explorer", ScanSearch],
      ["/bw_impact_analysis", "Impact analysis", Activity],
      ["/bw_risk_assessment", "BW risk", ShieldCheck],
      ["/bw_business_process", "Business processes", BookOpen],
      ["/bw_process_mapping", "Process mapping", ArrowLeftRight],
    ],
  },
];
export const assistant: Destination = [
  "/ai-assistant",
  "AI Assistant",
  Sparkles,
];
export const destinations = [...groups.flatMap((g) => g.links), assistant];
