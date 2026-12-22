import Debug "mo:base/Debug";

actor fraud_detection_ecosystem {
    var currentValue : Nat = 0;
    
    // Output debug status as shown on page 77 of the project report
    Debug.print(debug_show(currentValue));

    // Canister query and update functions
    public query func getStatus() : async Text {
        return "Fraud Detection Ecosystem Canister is active on ICP network.";
    };

    public func incrementAuditCounter() : async Nat {
        currentValue += 1;
        Debug.print("Transaction audit count incremented to: " # debug_show(currentValue));
        return currentValue;
    };
};
