try:
    from backend.routers import auth, analysis, admin, reports
    print("All routers imported successfully.")
except Exception as e:
    print(f"Error importing routers: {e}")
    import traceback
    traceback.print_exc()
