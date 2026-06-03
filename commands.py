from storage import (
    add_exchange,
    add_spend,
    get_balance,
    get_trip_summary,
    get_monthly_spend,
    CATEGORIES
)


def format_currency(amount, currency):
    if currency == "CNY":
        return f"¥{amount / 100:.2f}"
    elif currency == "USD":
        return f"${amount / 100:.2f}"
    else:
        return f"{amount / 100:.2f} {currency}"


def cmd_exchange(args):
    result = add_exchange(
        from_currency=args.from_currency,
        to_currency=args.to,
        cny_amount=args.cny_amount,
        rate=args.rate
    )
    print(f"换汇记录已添加!")
    print(f"  从: {result['from']}")
    print(f"  到: {result['to']}")
    print(f"  CNY金额: {format_currency(result['cny_amount'], 'CNY')}")
    print(f"  汇率: {result['rate']}")
    print(f"  换入外币: {format_currency(result['foreign_amount'], result['to'])}")
    print(f"  日期: {result['date']}")


def cmd_spend(args):
    try:
        result = add_spend(
            currency=args.currency,
            amount=args.amount,
            category=args.category,
            date=args.date,
            notes=args.notes
        )
        print(f"花费记录已添加!")
        print(f"  货币: {result['currency']}")
        print(f"  金额: {format_currency(result['amount'], result['currency'])}")
        print(f"  类别: {result['category']}")
        print(f"  日期: {result['date']}")
        print(f"  备注: {result['notes']}")
    except ValueError as e:
        print(f"错误: {e}")


def cmd_balance(args):
    balance, total_exchanged, total_spent = get_balance(args.currency)
    print(f"{args.currency} 余额统计:")
    print(f"  换入总额: {format_currency(total_exchanged, args.currency)}")
    print(f"  花费总额: {format_currency(total_spent, args.currency)}")
    print(f"  当前余额: {format_currency(balance, args.currency)}")


def cmd_trip_summary(args):
    summary = get_trip_summary(args.currency)
    print(f"{summary['currency']} 旅行汇总:")
    print(f"  换汇次数: {summary['exchange_count']} 次")
    print(f"  换入总额 (CNY): {format_currency(summary['total_cny'], 'CNY')}")
    print(f"  换入总额 ({summary['currency']}): {format_currency(summary['total_foreign_exchanged'], summary['currency'])}")
    print(f"  花费总额 ({summary['currency']}): {format_currency(summary['total_foreign_spent'], summary['currency'])}")
    print(f"  剩余 ({summary['currency']}): {format_currency(summary['remaining'], summary['currency'])}")


def cmd_monthly_spend(args):
    category_totals, spend_count = get_monthly_spend(args.month)
    print(f"{args.month} 月度花费统计 (共 {spend_count} 笔):")
    print("-" * 40)
    total = 0
    for cat, amount in category_totals.items():
        total += amount
        print(f"  {cat}: {amount / 100:.2f}")
    print("-" * 40)
    print(f"  总计: {total / 100:.2f} (各货币混合统计，未换算)")
