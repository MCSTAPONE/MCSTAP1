# -*- coding: utf-8 -*-

import re

from fastapi import APIRouter
from fastapi import Request
from fastapi import Form

from api.database import get_connection
from api.shared import templates
from services.ai_skills.coverage_analyzer import analyze_module
from services.ai_skills.process_viewer import get_process_steps
from services.ai_skills.process_coverage import analyze_process_coverage
from services.ai_skills.missing_assets import get_missing_assets
from services.ai_skills.automation_recommendation import get_automation_recommendation
from services.ai_skills.test_strategy import build_test_strategy
from services.ai_skills.test_plan import build_test_plan
from services.ai_skills.process_dependencies import get_process_dependencies
from services.ai_skills.history_service import get_recent_commands
from services.ai_skills.e2e_processes import get_e2e_process
from services.ai_skills.test_cases_builder import build_test_cases
from services.ai_skills.bw_impact_skill import (analyze_bw_impact)
from services.ai_skills.bw_dependency_skill import (show_bw_dependencies)
from services.ai_skills.bw_business_impact_skill import (show_business_impact)
from services.ai_skills.bw_risk_skill import (assess_bw_risk)
from services.ai_skills.bw_change_advisor import (analyze_bw_change)
from services.ai_skills.bo_report_dependency_skill import (find_reports_using_object)
from services.ai_skills.bo_report_impact_skill import (analyze_report_impact)
from services.ai_skills.bw_alert_skill import (show_bw_alerts)
from services.ai_skills.bw_health_status_skill import (get_bw_health_status)
from services.ai_skills.process_chain_monitor import (show_failed_process_chains)





router = APIRouter()

AI_CONTEXT = {}


@router.get("/ai-assistant")
def ai_assistant(request: Request):

    recent_commands = (
        get_recent_commands()
    )

    return templates.TemplateResponse(
        request=request,
        name="ai_assistant.html",
        context={
            "history": recent_commands
        }
    )


@router.post("/ai-assistant")
def ai_assistant_ask(
    request: Request,
    question: str = Form(...)
):

    global AI_CONTEXT

    answer = "I could not understand the question."

    global AI_CONTEXT

    answer = "I could not understand the question."

    question_upper = question.upper()
    
    # ====================================================
    # BW IMPACT ANALYSIS
    # ====================================================

    if question_upper.startswith(
        "ANALYZE BW IMPACT FOR "
    ):

        bw_object = question[
            len(
                "ANALYZE BW IMPACT FOR "
            ):
        ].strip()

        answer = analyze_bw_impact(
            bw_object
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # BW DEPENDENCY CHAIN
    # ====================================================

    if question_upper.startswith(
        "SHOW BW DEPENDENCIES FOR "
    ):

        bw_object = question[
            len(
                "SHOW BW DEPENDENCIES FOR "
            ):
        ].strip()

        answer = show_bw_dependencies(
            bw_object
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # BUSINESS IMPACT
    # ====================================================

    if question_upper.startswith(
        "SHOW BUSINESS IMPACT FOR "
    ):

        bw_object = question[
            len(
                "SHOW BUSINESS IMPACT FOR "
            ):
        ].strip()

        answer = show_business_impact(
            bw_object
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # BW RISK ASSESSMENT
    # ====================================================

    if question_upper.startswith(
        "ASSESS RISK FOR "
    ):

        bw_object = question[
            len(
                "ASSESS RISK FOR "
            ):
        ].strip()

        answer = assess_bw_risk(
            bw_object
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )  
        
    # ====================================================
    # BW CHANGE ADVISOR
    # ====================================================

    if question_upper.startswith(
        "ANALYZE BW CHANGE FOR "
    ):

        bw_object = question[
            len(
                "ANALYZE BW CHANGE FOR "
            ):
        ].strip()

        answer = analyze_bw_change(
            bw_object
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # BO REPORT DEPENDENCY
    # ====================================================

    if question_upper.startswith(
        "WHICH REPORTS USE "
    ):

        bw_object = question[
            len(
                "WHICH REPORTS USE "
            ):
        ].strip()

        answer = (
            find_reports_using_object(
                bw_object
            )
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # BO REPORT IMPACT ANALYSIS
    # ====================================================

    if question_upper.startswith(
        "WHICH REPORTS BREAK IF "
    ) and question_upper.endswith(
        " CHANGES"
    ):

        bw_object = question[
            len(
                "WHICH REPORTS BREAK IF "
            ):
        ]

        bw_object = bw_object.replace(
            " CHANGES",
            ""
        ).strip()

        answer = (
            analyze_report_impact(
                bw_object
            )
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # BW ALERTS
    # ====================================================

    if question_upper == "SHOW BW ALERTS":

        answer = show_bw_alerts()

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # BW HEALTH STATUS
    # ====================================================

    if question_upper == "BW HEALTH STATUS":

        answer = get_bw_health_status()

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # FAILED PROCESS CHAINS
    # ====================================================

    if question_upper == "SHOW FAILED PROCESS CHAINS":

        answer = (
            show_failed_process_chains()
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )                    
    
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO ai_command_history
        (
            command_text
        )
        VALUES
        (%s)
        """,
        (question,)
    )

    conn.commit()

    cur.close()
    conn.close()
    
    commands = [
        q.strip()
        for q in question.splitlines()
        if q.strip()
    ]

    if len(commands) > 1:

        final_answer = ""

        for command in commands:

            final_answer += (
                f"\n"
                f"{'=' * 60}\n"
                f"QUESTION: {command}\n"
                f"{'=' * 60}\n\n"
            )

            cmd_upper = command.upper()

            # -----------------------------
            # MODULE COVERAGE
            # -----------------------------
            if (
                "COVERAGE" in cmd_upper
                and not cmd_upper.startswith("SHOW ")
            ):

                detected_module = None

                modules = [
                    "CO","FI","MM","PM",
                    "PP","QM","SD",
                    "SCM","TR","WM"
                ]

                words = cmd_upper.split()

                for mod in modules:

                    if mod in words:
                        detected_module = mod
                        break

                if detected_module:

                    result = analyze_module(
                        detected_module
                    )

                    final_answer += (
                        f"Module: {result['module']}\n"
                        f"Processes: {result['processes']}\n"
                        f"Steps: {result['steps']}\n\n"
                    )

                continue

            # -----------------------------
            # PROCESS VIEWER
            # -----------------------------
            if cmd_upper.startswith("SHOW "):

                process_name = (
                    command
                    .replace("Show", "")
                    .replace("show", "")
                    .replace("Process", "")
                    .replace("process", "")
                    .strip()
                )

                process = get_process_steps(
                    process_name
                )

                if process:

                    final_answer += (
                        f"Process: "
                        f"{process['process_name']}\n"
                        f"Module: "
                        f"{process['module']}\n\n"
                    )

                continue

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    # ====================================================
    # MULTI COMMAND SUPPORT
    # ====================================================

    if "\n" in question:

        commands = [
            q.strip()
            for q in question.splitlines()
            if q.strip()
        ]

        answer = (
            "Multi-command mode is not yet enabled.\n\n"
            "Commands received:\n\n"
        )

        for idx, cmd in enumerate(
            commands,
            start=1
        ):

            answer += (
                f"{idx}. {cmd}\n"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    # ====================================================
    # FLOW BUILDER START
    # ====================================================

    if question_upper == "CREATE FLOW":

        AI_CONTEXT["mode"] = "FLOW_BUILDER"

        answer = (
            "Sure.\n\n"
            "What business process would you like to automate?\n\n"
            "Examples:\n"
            "- Cost Center\n"
            "- Purchase Order\n"
            "- Sales Order\n"
            "- Maintenance Plan\n"
            "- Work Order"
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    # ====================================================
    # FLOW CREATION CONFIRMATION
    # ====================================================

    if (
        AI_CONTEXT.get("mode") == "CREATE_FLOW"
        and question_upper == "YES"
    ):

        conn = get_connection()
        cur = conn.cursor()

        flow_name = AI_CONTEXT["flow_name"]
        assets = AI_CONTEXT["assets"]

        module = assets[0][2]

        description = (
            f"AI Generated Flow for "
            f"{flow_name.replace('_LIFECYCLE', '')}"
        )

        cur.execute(
            """
            INSERT INTO flow_master
            (
                flow_name,
                description,
                module,
                status
            )
            VALUES
            (%s,%s,%s,%s)
            RETURNING flow_id
            """,
            (
                flow_name,
                description,
                module,
                "Draft"
            )
        )

        flow_id = cur.fetchone()[0]

        step_no = 1

        for asset in assets:

            cur.execute(
                """
                INSERT INTO flow_steps
                (
                    flow_id,
                    sequence_no,
                    transaction_code
                )
                VALUES
                (%s,%s,%s)
                """,
                (
                    flow_id,
                    step_no,
                    asset[1]
                )
            )

            step_no += 1

        conn.commit()

        cur.close()
        conn.close()

        AI_CONTEXT.clear()

        answer = (
            f"Flow created successfully.\n\n"
            f"Flow Name: {flow_name}\n"
            f"Flow ID: {flow_id}"
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    # ====================================================
    # FLOW BUILDER RECOMMENDATION ENGINE
    # ====================================================

    if AI_CONTEXT.get("mode") == "FLOW_BUILDER":

        process_name = question.strip()

        conn = get_connection()
        cur = conn.cursor()

        search_text = process_name.upper()

        cur.execute(
            """
            SELECT
                asset_name,
                transaction_code,
                module
            FROM repository_assets
            WHERE
                UPPER(asset_name) LIKE %s
                OR
                UPPER(description) LIKE %s
            ORDER BY transaction_code
            """,
            (
                f"%{search_text}%",
                f"%{search_text}%"
            )
        )

        matching_assets = cur.fetchall()

        if matching_assets:

            flow_name = (
                process_name.upper()
                .replace(" ", "_")
                + "_LIFECYCLE"
            )

            AI_CONTEXT["mode"] = "CREATE_FLOW"
            AI_CONTEXT["flow_name"] = flow_name
            AI_CONTEXT["assets"] = matching_assets

            answer = (
                f"Recommended Flow\n\n"
                f"Flow Name:\n"
                f"{flow_name}\n\n"
            )

            step_no = 1

            for asset in matching_assets:

                answer += (
                    f"Step {step_no}\n"
                    f"{asset[0]}\n\n"
                )

                step_no += 1

            answer += "\nType YES to create this flow."

        else:

            cur.execute(
                """
                SELECT
                    process_id,
                    process_name,
                    module,
                    flow_type,
                    description
                FROM sap_process_library
                WHERE
                    UPPER(process_name) LIKE %s
                """,
                (
                    f"%{search_text}%",
                )
            )

            process = cur.fetchone()

            if process:

                AI_CONTEXT["mode"] = "PROCESS_LIBRARY"

                AI_CONTEXT["process_id"] = process[0]

                answer = (
                    f"Repository Coverage: 0%\n\n"
                    f"I found a standard SAP process.\n\n"
                    f"Process Name: {process[1]}\n"
                    f"Module: {process[2]}\n"
                    f"Flow Type: {process[3]}\n\n"
                    f"{process[4]}\n\n"
                    f"Would you like to view the process steps?\n\n"
                    f"Type YES to continue."
                )

            else:

                answer = (
                    f"No repository assets found.\n\n"
                    f"No process knowledge found.\n\n"
                    f"Suggested Next Steps:\n\n"
                    f"1. Create repository assets\n"
                    f"2. Import automation scripts\n"
                    f"3. Record business process in Script Studio"
                )

                AI_CONTEXT.clear()

        cur.close()
        conn.close()
        
        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    # ====================================================
    # PROCESS LIBRARY
    # ====================================================

    if (
        AI_CONTEXT.get("mode") == "PROCESS_LIBRARY"
        and question_upper == "YES"
    ):

        conn = get_connection()

        cur = conn.cursor()

        process_id = AI_CONTEXT["process_id"]

        cur.execute(
            """
            SELECT
                process_name,
                module,
                flow_type
            FROM sap_process_library
            WHERE process_id = %s
            """,
            (process_id,)
        )

        process_info = cur.fetchone()

        process_name = process_info[0]
        module = process_info[1]
        flow_type = process_info[2]

        cur.execute(
            """
            SELECT
                sequence_no,
                transaction_code,
                step_name
            FROM sap_process_steps
            WHERE process_id = %s
            ORDER BY sequence_no
            """,
            (process_id,)
        )

        rows = cur.fetchall()

        answer = (
            "Standard SAP Process\n\n"
        )

        for row in rows:

            answer += (
                f"{row[0]}. "
                f"{row[1]} - "
                f"{row[2]}\n"
            )

        AI_CONTEXT["mode"] = "CREATE_PLACEHOLDER"

        AI_CONTEXT["process_id"] = process_id

        AI_CONTEXT["process_name"] = process_name

        AI_CONTEXT["module"] = module

        AI_CONTEXT["flow_type"] = flow_type

        answer += (
            "\n\n"
            "Repository Coverage: 0%\n\n"
            "Would you like me to create a Placeholder Flow?\n\n"
            "Type YES to continue."
        )

        cur.close()
        conn.close()

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    # ====================================================
    # CREATE PLACEHOLDER FLOW
    # ====================================================

    if (
        AI_CONTEXT.get("mode") == "CREATE_PLACEHOLDER"
        and question_upper == "YES"
    ):

        conn = get_connection()

        cur = conn.cursor()

        process_id = AI_CONTEXT["process_id"]

        process_name = AI_CONTEXT["process_name"]

        module = AI_CONTEXT["module"]

        flow_type = AI_CONTEXT["flow_type"]

        flow_name = (
            process_name.upper()
            .replace(" ", "_")
            + "_PLACEHOLDER"
        )

        cur.execute(
            """
            INSERT INTO flow_master
            (
                flow_name,
                description,
                module,
                status
            )
            VALUES
            (%s,%s,%s,%s)
            RETURNING flow_id
            """,
            (
                flow_name,
                "AI Generated Placeholder Flow",
                module,
                "Draft"
            )
        )

        flow_id = cur.fetchone()[0]

        cur.execute(
            """
            SELECT
                sequence_no,
                transaction_code
            FROM sap_process_steps
            WHERE process_id = %s
            ORDER BY sequence_no
            """,
            (process_id,)
        )

        steps = cur.fetchall()

        for step in steps:

            cur.execute(
                """
                INSERT INTO flow_steps
                (
                    flow_id,
                    sequence_no,
                    transaction_code
                )
                VALUES
                (%s,%s,%s)
                """,
                (
                    flow_id,
                    step[0],
                    step[1]
                )
            )

        conn.commit()

        cur.close()
        conn.close()

        AI_CONTEXT.clear()

        answer = (
            f"Placeholder Flow Created Successfully\n\n"
            f"Flow Name: {flow_name}\n"
            f"Flow ID: {flow_id}\n"
            f"Module: {module}\n\n"
            f"Repository Coverage: 0%\n\n"
            f"Next Step:\n"
            f"Create Repository Assets for the process."
        )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
                    )

    # ====================================================
    # COVERAGE ANALYSIS
    # ====================================================

    if (
        "COVERAGE" in question_upper
        and not question_upper.startswith("SHOW ")
    ):
        detected_module = None

        modules = [
            "CO",
            "FI",
            "MM",
            "PM",
            "PP",
            "QM",
            "SD",
            "SCM",
            "TR",
            "WM"
        ]

        words = question_upper.split()

        for mod in modules:

            if mod in words:
                detected_module = mod
                break

        if detected_module is not None:

            result = analyze_module(
                detected_module
            )

            answer = (
                f"Coverage Analysis\n\n"
                f"Module: {result['module']}\n\n"
                f"Processes: {result['processes']}\n"
                f"Process Steps: {result['steps']}\n\n"
                f"Processes:\n\n"
            )

            for process_name in result["process_list"]:

                answer += (
                    f"- {process_name}\n"
                )

        else:

            answer = (
                "Coverage Analysis\n\n"
                "Please specify a module.\n\n"
                "Examples:\n"
                "- Analyze CO Coverage\n"
                "- Analyze MM Coverage\n"
                "- Analyze SD Coverage\n"
                "- Analyze FI Coverage"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    # ====================================================
    # MISSING ASSETS
    # ====================================================

    if (
        question_upper.startswith(
            "SHOW MISSING ASSETS FOR "
        )
    ):

        process_name = question.strip()

        process_name = re.sub(
            r"(?i)^show\s+missing\s+assets\s+for\s+",
            "",
            process_name
        )

        process_name = process_name.strip()

        result = get_missing_assets(
            process_name
        )

        if result:

            answer = (
                f"Missing Assets Analysis\n\n"
                f"Process: {result['process_name']}\n"
                f"Module: {result['module']}\n\n"
                f"Missing Assets:\n\n"
            )

            if result["missing"]:

                for tx in result["missing"]:

                    answer += (
                        f"❌ {tx}\n"
                    )

                answer += (
                    "\nRecommendation:\n\n"
                    "Create automation assets "
                    "for the missing transactions."
                )

            else:

                answer += (
                    "No missing assets found.\n\n"
                    "Coverage appears complete."
                )

        else:

            answer = (
                f"Process not found:\n\n"
                f"{process_name}"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    # ====================================================
    # PROCESS VIEWER
    # ====================================================

    if (
        question_upper.startswith("SHOW ")
        and "COVERAGE" not in question_upper
        and not question_upper.startswith(
            "SHOW MISSING ASSETS FOR "
        )
        and not question_upper.startswith(
            "SHOW PROCESS DEPENDENCIES FOR "
        )
        and not question_upper.endswith(
            " PROCESS"
        )
    ):

        process_name = (
            question
            .replace("Show", "")
            .replace("show", "")
            .replace("Process", "")
            .replace("process", "")
            .strip()
        )

        process = get_process_steps(
            process_name
        )

        if process:

            answer = (
                f"Process: "
                f"{process['process_name']}\n\n"
                f"Module: "
                f"{process['module']}\n\n"
                f"Steps:\n\n"
            )

            for step in process["steps"]:

                answer += (
                    f"{step[0]}. "
                    f"{step[1]} - "
                    f"{step[2]}\n"
                )

        else:

            answer = (
                f"Process not found:\n\n"
                f"{process_name}"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
        
    # ====================================================
    # PROCESS COVERAGE
    # ====================================================

    if (
        question_upper.startswith("SHOW ")
        and "COVERAGE" in question_upper
    ):
    

        process_name = question.strip()

        process_name = re.sub(
            r"(?i)^show\s+",
            "",
            process_name
        )

        process_name = re.sub(
            r"(?i)\s+coverage$",
            "",
            process_name
        )

        process_name = process_name.strip()
        
        result = analyze_process_coverage(process_name)

        if result:

            answer = (
                f"Coverage Analysis\n\n"
                f"Process: {result['process_name']}\n"
                f"Module: {result['module']}\n\n"
                f"Required Transactions: "
                f"{result['required']}\n\n"
            )

            answer += "Available:\n\n"

            for tx in result["available"]:

                answer += (
                    f"✅ {tx}\n"
                )

            answer += "\nMissing:\n\n"

            for tx in result["missing"]:

                answer += (
                    f"❌ {tx}\n"
                )

            answer += (
                f"\nCoverage: "
                f"{result['coverage']}%"
            )

        else:

            answer = (
                f"Process not found:\n\n"
                f"{process_name}"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
    
    
    # ====================================================
    # AUTOMATION RECOMMENDATION
    # ====================================================

    if question_upper == "WHAT SHOULD WE AUTOMATE NEXT?":

        recommendations = (
            get_automation_recommendation()
        )

        answer = (
            "Automation Recommendations\n\n"
        )

        rank = 1

        for item in recommendations:

            answer += (
                f"{rank}. "
                f"{item['process']}\n"
                f"Module: {item['module']}\n"
                f"Coverage: {item['coverage']}%\n"
                f"Gap: {item['gap']}%\n\n"
            )

            rank += 1

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
    
    
    # ====================================================
    # TOP AUTOMATION OPPORTUNITIES
    # ====================================================

    if question_upper == "TOP AUTOMATION OPPORTUNITIES":

        recommendations = (
            get_automation_recommendation()
        )

        answer = (
            "Top Automation Opportunities\n\n"
        )

        for item in recommendations:

            answer += (
                f"Process: "
                f"{item['process']}\n"
                f"Module: "
                f"{item['module']}\n"
                f"Coverage: "
                f"{item['coverage']}%\n\n"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }   
        )
    
    # ====================================================
    # TEST STRATEGY
    # ====================================================

    if question_upper.startswith(
        "BUILD TEST STRATEGY FOR "
    ):

        process_name = re.sub(
            r"(?i)^build test strategy for\s+",
            "",
            question
        ).strip()

        result = build_test_strategy(
            process_name
        )

        if result:

            answer = (
                f"Test Strategy\n\n"
                f"Process: {result['process']}\n"
                f"Module: {result['module']}\n\n"
                f"Scope:\n\n"
            )

            for step in result["steps"]:

                answer += (
                    f"- {step[0]} "
                    f"{step[1]}\n"
                )

        else:

            answer = (
                f"Process not found:\n\n"
                f"{process_name}"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
    
    # ====================================================
    # BUILD TEST PLAN
    # ====================================================

    if question_upper.startswith(
        "BUILD TEST PLAN FOR "
    ):

        process_name = re.sub(
            r"(?i)^build test plan for\s+",
            "",
            question
        ).strip()

        result = build_test_plan(
            process_name
        )

        if result:

            answer = (
                f"Test Plan\n\n"
                f"Process: {result['process']}\n"
                f"Module: {result['module']}\n\n"
            )

            test_case_no = 1

            for step in result["steps"]:

                answer += (
                    f"TC{str(test_case_no).zfill(3)}\n"
                    f"Transaction: {step[1]}\n"
                    f"Action: {step[2]}\n\n"
                )

                test_case_no += 1

        else:

            answer = (
                f"Process not found:\n\n"
                f"{process_name}"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
        
    # ====================================================
    # PROCESS DEPENDENCIES
    # ====================================================

    if question_upper.startswith(
        "SHOW PROCESS DEPENDENCIES FOR "
    ):

        process_name = re.sub(
            r"(?i)^show process dependencies for\s+",
            "",
            question
        ).strip()
        
        result = get_process_dependencies(
            process_name
        )

        if result:

            answer = (
                f"Process Dependencies\n\n"
                f"Process: {result['process_name']}\n"
                f"Module: {result['module']}\n\n"
            )

            step_count = len(
                result["steps"]
            )

            current_step = 1

            for step in result["steps"]:

                answer += (
                    f"{step[1]}"
                    f" - "
                    f"{step[2]}"
                )

                if current_step < step_count:

                    answer += (
                        "\n↓\n"
                    )

                current_step += 1

        else:

            answer = (
                f"Process not found:\n\n"
                f"{process_name}"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
    
    
    # ====================================================
    # END TO END PROCESS INTELLIGENCE
    # ====================================================

    if question_upper.startswith(
        "SHOW "
    ) and question_upper.endswith(
        " PROCESS"
    ):

        process_name = re.sub(
            r"(?i)^show\s+",
            "",
            question
        )

        process_name = re.sub(
            r"(?i)\s+process$",
            "",
            process_name
        ).strip()

        e2e_process = get_e2e_process(
            process_name
        )

        if e2e_process:

            answer = (
                f"{process_name}\n\n"
            )

            for idx, step in enumerate(
                e2e_process
            ):

                answer += step

                if idx < len(e2e_process) - 1:

                    answer += "\n↓\n"

        else:

            answer = (
                f"End-to-End Process "
                f"not found:\n\n"
                f"{process_name}"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )

    
    # ====================================================
    # SAVE TEST CASES
    # ====================================================

    if (
        AI_CONTEXT.get("mode")
        == "SAVE_TEST_CASES"
        and question_upper == "YES"
    ):

        conn = get_connection()
        cur = conn.cursor()

        process_name = (
            AI_CONTEXT["process_name"]
        )

        module = (
            AI_CONTEXT["module"]
        )

        steps = (
            AI_CONTEXT["steps"]
        )

        saved = 0

        for step in steps:

            transaction_code = step[1]
            step_name = step[2]

            asset_name = (
                transaction_code
                + "_"
                + step_name.upper()
                .replace(" ", "_")
            )

            script_name = (
                asset_name
                + ".py"
            )
            
            cur.execute(
                """
                SELECT COUNT(*)
                FROM repository_assets
                WHERE
                    module = %s
                    AND transaction_code = %s
                """,
                (
                    module,
                    transaction_code
                )
            )

            exists = cur.fetchone()[0]

            if exists > 0:
                continue

            cur.execute(
                """
                INSERT INTO repository_assets
                (
                    asset_name,
                    module,
                    transaction_code,
                    script_name,
                    description,
                    status
                )
                VALUES
                (%s,%s,%s,%s,%s,%s)
                """,
                (
                    asset_name,
                    module,
                    transaction_code,
                    script_name,
                    "Generated from AI Test Case Builder",
                    "Draft"
                )
            )

            saved += 1

        conn.commit()

        cur.close()
        conn.close()

        AI_CONTEXT.clear()

        if saved > 0:

            answer = (
                f"Repository Assets Created Successfully\n\n"
                f"Process: {process_name}\n"
                f"Module: {module}\n\n"
                f"Assets Created: {saved}"
            )

        else:

            answer = (
                f"No New Assets Created\n\n"
                f"Process: {process_name}\n"
                f"Module: {module}\n\n"
                f"All repository assets already exist."
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
            
    # ====================================================
    # BUILD TEST CASES
    # ====================================================

    if question_upper.startswith(
        "BUILD TEST CASES FOR "
    ):

        process_name = re.sub(
            r"(?i)^build test cases for\s+",
            "",
            question
        ).strip()

        result = build_test_cases(
            process_name
        )

        if result:

            answer = (
                f"Test Cases\n\n"
                f"Process: {result['process']}\n"
                f"Module: {result['module']}\n\n"
            )

            tc_no = 1

            for step in result["steps"]:

                answer += (
                    f"TC{str(tc_no).zfill(3)}\n\n"
                    f"Transaction: {step[1]}\n"
                    f"Description: {step[2]}\n\n"
                    f"Expected Result:\n"
                    f"{step[2]} executed successfully.\n\n"
                    f"{'-' * 40}\n\n"
                )

                tc_no += 1

            AI_CONTEXT["mode"] = (
                "SAVE_TEST_CASES"
            )

            AI_CONTEXT["process_name"] = (
                result["process"]
            )

            AI_CONTEXT["module"] = (
                result["module"]
            )

            AI_CONTEXT["steps"] = (
                result["steps"]
            )

            answer += (
                "\n\n"
                "Would you like me to save "
                "these test cases as Repository Assets?\n\n"
                "Type YES to continue."
            )

        else:

            answer = (
                f"Process not found:\n\n"
                f"{process_name}"
            )

        return templates.TemplateResponse(
            request=request,
            name="ai_assistant.html",
            context={
                "answer": answer,
                "history": get_recent_commands()
            }
        )
    
        
    # ====================================================
    # TRANSACTION SEARCH
    # ====================================================

    conn = get_connection()
    cur = conn.cursor()

    transaction_match = re.search(
        r"\b[A-Z]{2,5}[0-9]{2,3}[A-Z]?\b",
        question_upper
    )

    if transaction_match:

        transaction_code = transaction_match.group()

        cur.execute(
            """
            SELECT
                asset_name,
                module,
                transaction_code,
                script_name
            FROM repository_assets
            WHERE transaction_code = %s
            """,
            (transaction_code,)
        )

        asset = cur.fetchone()

        if asset:

            answer = (
                f"Yes.\n\n"
                f"Transaction: {asset[2]}\n"
                f"Module: {asset[1]}\n"
                f"Asset Name: {asset[0]}\n"
                f"Script: {asset[3]}"
            )

        else:

            answer = (
                f"No repository asset found "
                f"for transaction {transaction_code}."
            )

    else:

        modules = [
            "PM",
            "MM",
            "FI",
            "CO",
            "SD",
            "WM",
            "QM",
            "PP",
            "SCM",
            "LO",
            "TR",
            "PLM",
            "PROC"
        ]

        detected_module = None

        for mod in modules:

            if mod in question_upper:

                detected_module = mod
                break

        if detected_module:

            cur.execute(
                """
                SELECT
                    asset_name
                FROM repository_assets
                WHERE module = %s
                ORDER BY asset_name
                """,
                (detected_module,)
            )

            rows = cur.fetchall()

            if rows:

                answer = (
                    f"{detected_module} Repository Assets:\n\n"
                )

                for row in rows:

                    answer += f"- {row[0]}\n"

            else:

                answer = (
                    f"Module {detected_module} recognized.\n\n"
                    f"No repository assets found yet."
                )

    cur.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="ai_assistant.html",
        context={
            "answer": answer,
            "history": get_recent_commands()
        }
    )