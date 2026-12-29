package com.jk.explore.problems.leetcode.p2043.v2;

import java.util.*;

public class SimpleBankSystem {

    private final long[] balance;

    public SimpleBankSystem(long[] balance) {
        this.balance = balance.clone();
    }

    public boolean transfer(int account1, int account2, long money) {
        return exists(account2) && withdraw(account1, money) && deposit(account2, money);
    }

    public boolean deposit(int account, long money) {
        if (!exists(account)) return false;
        balance[account - 1] += money;
        return true;
    }

    public boolean withdraw(int account, long money) {
        if (!exists(account) || balance[account - 1] < money) return false;
        balance[account - 1] -= money;
        return true;
    }

    private boolean exists(int account) {
        return account >= 1 && account <= balance.length;
    }
}
