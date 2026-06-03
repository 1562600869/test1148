import argparse
from commands import (
    cmd_exchange,
    cmd_spend,
    cmd_balance,
    cmd_trip_summary,
    cmd_monthly_spend
)
from storage import CATEGORIES, validate_month_format


def main():
    parser = argparse.ArgumentParser(description="出境旅游换汇和花费追踪工具")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    exchange_parser = subparsers.add_parser("exchange", help="记录换汇")
    exchange_parser.add_argument("--from", dest="from_currency", required=True, help="源货币")
    exchange_parser.add_argument("--to", required=True, help="目标货币")
    exchange_parser.add_argument("--cny-amount", type=int, required=True, help="CNY金额（整数分）")
    exchange_parser.add_argument("--rate", type=float, required=True, help="汇率")

    spend_parser = subparsers.add_parser("spend", help="记录花费")
    spend_parser.add_argument("--currency", required=True, help="货币")
    spend_parser.add_argument("--amount", type=int, required=True, help="金额（整数分，外币）")
    spend_parser.add_argument("--category", required=True, choices=CATEGORIES,
                              help=f"类别: {', '.join(CATEGORIES)}")
    spend_parser.add_argument("--date", required=True, help="日期 (YYYY-MM-DD)")
    spend_parser.add_argument("--notes", default="", help="备注")

    balance_parser = subparsers.add_parser("balance", help="查询余额")
    balance_parser.add_argument("--currency", required=True, help="货币")

    trip_summary_parser = subparsers.add_parser("trip-summary", help="旅行汇总")
    trip_summary_parser.add_argument("--currency", required=True, help="货币")

    monthly_spend_parser = subparsers.add_parser("monthly-spend", help="月度花费统计")
    monthly_spend_parser.add_argument("--month", required=True, help="月份 (YYYY-MM)")

    args = parser.parse_args()

    try:
        if args.command == "exchange":
            cmd_exchange(args)
        elif args.command == "spend":
            cmd_spend(args)
        elif args.command == "balance":
            cmd_balance(args)
        elif args.command == "trip-summary":
            cmd_trip_summary(args)
        elif args.command == "monthly-spend":
            validate_month_format(args.month)
            cmd_monthly_spend(args)
        else:
            parser.print_help()
    except ValueError as e:
        print(f"错误: {e}")


if __name__ == "__main__":
    main()
