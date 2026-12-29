package com.jk.explore.problems.leetcode.p2043.v1;

import java.util.*;

public class SimpleBankSystem {

    private final MyHashMap<Integer, Long> accounts = new MyHashMap<>();

    public SimpleBankSystem(long[] balance) {
        for (int i = 0; i < balance.length; i++) accounts.put(i + 1, balance[i]);
    }

    public boolean transfer(int account1, int account2, long money) {
        return accounts.containsKey(account2) && withdraw(account1, money) && deposit(account2, money);
    }

    public boolean deposit(int account, long money) {
        if (!accounts.containsKey(account)) return false;
        accounts.put(account, accounts.get(account) + money);
        return true;
    }

    public boolean withdraw(int account, long money) {
        if (!accounts.containsKey(account) || accounts.get(account) < money) return false;
        accounts.put(account, accounts.get(account) - money);
        return true;
    }
}
