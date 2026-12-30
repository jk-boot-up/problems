package com.jk.explore.problems.leetcode.p1233.v1;

import java.util.ArrayList;
import java.util.List;

public class RemoveSubFolders {

    public List<String> removeSubfolders(String[] folder) {
        MyHashSet<String> all = new MyHashSet<>();
        for (String f : folder) all.add(f);
        List<String> out = new ArrayList<>();
        for (String f : folder) {
            boolean inside = false;
            for (int i = f.lastIndexOf('/'); i > 0 && !inside; i = f.lastIndexOf('/', i - 1)) inside = all.contains(f.substring(0, i));
            if (!inside) out.add(f);
        }
        return out;
    }
}
