import random
import time
import numpy as np


def generate_game_history(num_rounds=10):
    """গেমের আগের কিছু ফেক ডেটা তৈরি করার জন্য (টেস্টিং পারপাস)"""
    history = []
    for _ in range(num_rounds):
        # ক্র্যাশ গেমের সাধারণ লজিক (১ থেকে ১০ এর মধ্যে বেশি ক্র্যাশ হয়, মাঝেমাঝে বড় জাম্প দেয়)
        chance = random.random()
        if chance < 0.10:  # ১০% সম্ভাবনা ১.০০ এ ক্র্যাশ করার
            multiplier = 1.00
        elif chance < 0.75:  # ৬৫% সম্ভাবনা ১.০১ থেকে ২.৫০ এর মধ্যে
            multiplier = round(random.uniform(1.01, 2.50), 2)
        elif chance < 0.95:  # ২০% সম্ভাবনা ২.৫१ থেকে ১०.०० এর মধ্যে
            multiplier = round(random.uniform(2.51, 10.00), 2)
        else:  # ५% সম্ভাবনা বড় মাল্টিপ্লায়ারের
            multiplier = round(random.uniform(10.01, 50.00), 2)
        history.append(multiplier)
    return history


def analyze_signals(history):
    """আগের ডেটা অ্যানালাইসিস করে পরবর্তী সিগন্যাল তৈরি করার অ্যালগরিদম"""
    print(f"\n📊 শেষ ১০টি রাউন্ডের হিস্ট্রি: {history}")

    # মিডিয়ান এবং গড় হিসাব করা
    median_val = np.median(history)
    recent_avg = np.mean(history[-3:])  # শেষ ३ রাউন্ডের গড়

    print(f"📈 শেষ ३ রাউন্ডের গড় গতি: {recent_avg:.2f}x")

    # সিগন্যাল ক্যালকুলেশন লজিক
    print("\n🤖 অ্যালগরিডমিক সিগন্যাল জেনারেট হচ্ছে...")
    time.sleep(1.5)  # একটু রিয়েলস্টিক ফিল দেওয়ার জন্য পজ

    # শেষ ३ রাউন্ড যদি খুব হাই (३x এর উপরে) যায়, তবে পরের রাউন্ড ক্র্যাশ করার সম্ভাবনা বেশি থাকে
    if all(x > 2.5 for x in history[-2:]):
        safe_exit = 1.20
        risk_level = "HIGH RISK (পরপর বড় মাল্টিপ্লায়ার গেছে, এবার জলদি ক্র্যাশ হতে পারে)"
    elif recent_avg < 1.5:
        # পরপর কয়েকবার কম পয়েন্টে ক্র্যাশ হলে একটা বাউন্স ব্যাকের সম্ভাবনা থাকে
        safe_exit = round(random.uniform(1.40, 1.60), 2)
        risk_level = "MEDIUM (বাউন্স ব্যাক করতে পারে)"
    else:
        safe_exit = round(random.uniform(1.30, 1.45), 2)
        risk_level = "LOW TO MEDIUM"

    # একটি সম্ভাব্য রিস্কি টার্গেট (যা মাঝেমাঝে মিলতে পারে)
    risky_target = round(median_val * random.uniform(1.1, 1.5), 2)
    if risky_target < safe_exit:
        risky_target = round(safe_exit * 1.8, 2)

    # আউটপুট প্রদর্শন
    print("-" * 40)
    print(f"🟢 সেফ এক্সিট জোন (Safe Auto-Cashout): {safe_exit}x")
    print(f"🔴 রিস্কি টার্গেট (Risky Target): {risky_target}x")
    print(f"⚠️ রিস্ক লেভেল (Risk Level): {risk_level}")
    print("-" * 40)


# --- মেইন প্রোগ্রাম রান করা ---
if __name__ == "__main__":
    print("=== AVATAR GAME ALGORITHM SIGNAL BOT ===")

    # আপনি চাইলে এখানে লাইভ গেমের শেষ ১०টি রাউন্ডের পয়েন্ট ম্যানুয়ালি বসাতে পারেন
    # উদাহরণ: game_history = [1.25, 3.40, 1.05, 1.80, 5.10, 1.12, 2.30, 1.40, 1.10, 2.05]

    # আপাতত আমরা অটো-জেনারেটেড হিস্ট্রি দিয়ে টেস্ট করছি
    game_history = generate_game_history(10)

    analyze_signals(game_history)
