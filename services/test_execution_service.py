# services/test_execution_service.py

from datetime import datetime

from services.test_case_executor import (
    TestCaseExecutor
)

from services.execution_history_service import (
    ExecutionHistoryService
)


class TestExecutionService:

    def execute_test_case(
        self,
        test_case_id
    ):

        start_time = datetime.now()

        execution_id = ExecutionHistoryService.create_execution(
            test_case_id=test_case_id,
            title=test_case_id,
            tdc_id=None,
            sdc_id=None,
            executed_by="SYSTEM"
        )

        executor = TestCaseExecutor()

        try:

            result = executor.execute(
                test_case_id
            )

            for seq_no, asset_result in enumerate(
                result.get("results", []),
                start=1
            ):

                ExecutionHistoryService.save_execution_detail(
                    execution_id=execution_id,
                    asset_name=asset_result.get("asset"),
                    sequence_no=seq_no,
                    status="SUCCESS",
                    result_message=asset_result.get("status")
                )

            status = result.get(
                "status",
                "SUCCESS"
            )

            ExecutionHistoryService.complete_execution(
                execution_id=execution_id,
                status=status,
                start_time=start_time
            )

            return result

        except Exception as ex:

            ExecutionHistoryService.complete_execution(
                execution_id=execution_id,
                status="FAILED",
                start_time=start_time
            )

            raise ex