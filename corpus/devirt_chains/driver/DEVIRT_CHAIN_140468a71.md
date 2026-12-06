# Devirtualized pseudocode — chain driver_140468a71

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140468a71` |
| seed | `0x643dd2d73286a15f` |
| insns_emulated | `4000` |
| expected_insns | `1012` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3276b3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 943 |
| raw mem_writes | 7105 |
| stmts after lifting | 8048 |
| constant-only writes before fold | 7301 |
| constant-only writes after fold  | 7301 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 6607 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3276b5
```

## CSE common sub-expressions

```
    t1 = (v2846 - v2916)
    t2 = (v3008 - v2944)
    t3 = (v4748 ^ v4746)
    t4 = (v4750 * v4746)
    t5 = (v4761 >> 0x3c)
    t6 = (v4770 >> 0x20)
    t7 = (v4772 >> (zext<64>(extract<7:0>(v4763)) & 0x3f))
    t8 = (v4779 ^ v4757)
    t9 = (v4795 ^ v4793)
   t10 = (v4797 * v4793)
   t11 = (v4808 >> 0x3c)
   t12 = (v4817 >> 0x20)
   t13 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t14 = (v4786 * v4746)
   t15 = (v4826 ^ v4804)
   t16 = (v4837 * v4793)
   t17 = (v4844 ^ v4833)
   t18 = (v4921 ^ v4914)
   t19 = concat(0x0, ((v4935 == 0) ? 0x1 : 0x0))
   t20 = (v4952 ^ v4950)
   t21 = (v4954 * v4950)
   t22 = (v4965 >> 0x3c)
   t23 = (v4974 >> 0x20)
   t24 = (v4976 >> (zext<64>(extract<7:0>(v4967)) & 0x3f))
   t25 = (v4983 ^ v4961)
   t26 = (v4990 * v4950)
   t27 = (v4997 ^ v4833)
   t28 = (v5008 ^ v5001)
   t29 = concat(0x0, ((v5022 == 0) ? 0x1 : 0x0))
   t30 = (v5017 | v4930)
   t31 = concat(extract<63:8>(v4930), ((v5042 == 1) ? 0x1 : 0x0))
   t32 = concat(extract<63:8>(v4930), 0x0)
   t33 = (v5055 ^ v5053)
   t34 = (v5057 * v5053)
   t35 = (v5068 >> 0x3c)
   t36 = (v5077 >> 0x20)
   t37 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t38 = (v5086 ^ v5064)
   t39 = (v5093 * v5053)
   t40 = (v5100 ^ v4833)
   t41 = concat(0x0, ((v5133 == 0) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v5133 == 1) ? 0x1 : 0x0))
   t43 = (v5154 ^ v5152)
   t44 = (v5156 * v5152)
   t45 = (v5167 >> 0x3c)
   t46 = (v5176 >> 0x20)
   t47 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t48 = (v5185 ^ v5163)
   t49 = (v5214 * v5152)
   t50 = (v5221 ^ v4833)
   t51 = (v5243 - v4893)
   t52 = (v5276 + v5255)
   t53 = (v5794 ^ v5792)
   t54 = (v5796 * v5792)
   t55 = (v5807 >> 0x3c)
   t56 = (v5816 >> 0x20)
   t57 = (v5818 >> (zext<64>(extract<7:0>(v5809)) & 0x3f))
   t58 = (v5834 ^ v5832)
   t59 = (v5836 * v5832)
   t60 = (v5847 >> 0x3c)
   t61 = (v5856 >> 0x20)
   t62 = (v5858 >> (zext<64>(extract<7:0>(v5849)) & 0x3f))
   t63 = (v5825 ^ v5803)
   t64 = (v5872 * v5792)
   t65 = (v5865 ^ v5843)
   t66 = (v5883 * v5832)
   t67 = (v5879 ^ v5890)
   t68 = (v5901 ^ v5894)
   t69 = (v5912 ^ v5910)
   t70 = (v5914 * v5910)
   t71 = (v5925 >> 0x3c)
   t72 = (v5934 >> 0x20)
   t73 = (v5936 >> (zext<64>(extract<7:0>(v5927)) & 0x3f))
   t74 = (v5943 ^ v5921)
   t75 = (v5950 * v5910)
   t76 = (v5957 ^ v5890)
   t77 = (v5968 ^ v5961)
   t78 = (v5970 | v5903)
   t79 = (v4744 ^ v5984)
   t80 = (v5986 * v5984)
   t81 = (v5997 >> 0x3c)
   t82 = (v6006 >> 0x20)
   t83 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
   t84 = (v6015 ^ v5993)
   t85 = (v6022 * v5984)
   t86 = (v6029 ^ v5890)
   t87 = (v6040 ^ v6033)
   t88 = (v6042 | v5977)
   t89 = concat(extract<63:8>(v5977), ((v6054 == 0) ? 0x1 : 0x0))
   t90 = (v6253 * v5701)
   t91 = (v6259 | v6261)
   t92 = (v6255 + v6261)
   t93 = (v6270 - v6263)
   t94 = zext<?>(v6286)
   t95 = (v6287 + v6276)
   t96 = zext<?>(v6315)
   t97 = (v6313 - v6316)
   t98 = (v6405 & v6403)
   t99 = (v6274 & v6403)
  t100 = (v6284 & v6403)
  t101 = (v6323 & v6403)
  t102 = (v6261 >> 0x27)
  t103 = (v6300 >> 0x27)
  t104 = zext<?>(v6449)
  t105 = zext<?>(v6452)
  t106 = concat(0x0, (((~(v6469) & ~(v6473)) == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, (((~(v6486) & ~(v6490)) == 1) ? 0x1 : 0x0))
  t108 = (v6325 & v6403)
  t109 = zext<?>(v6509)
  t110 = zext<?>(v6518)
  t111 = zext<?>(v6535)
  t112 = zext<?>(v6544)
  t113 = (v6545 << 0x27)
  t114 = (v6562 + v6555)
  t115 = (v6758 - v6751)
  t116 = (v6768 + v6760)
  t117 = (v6800 + v6794)
  t118 = (v7006 - v3938)
  t119 = (v7016 + v7008)
  t120 = (v7084 - v6287)
  t121 = (v7304 + v6287)
  t122 = (v7425 - v7423)
  t123 = (v7437 + v7423)
  t124 = (v7460 * v5701)
  t125 = (v7466 + v6272)
  t126 = (v7498 - v6856)
  t127 = (v7500 + v7491)
  t128 = (v7540 + v7532)
  t129 = (v7718 | v2965)
  t130 = (v7720 | v4937)
  t131 = (v7727 | v5024)
  t132 = (v7750 * v7748)
  t133 = (v7756 + v7752)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2050)
  t142 = extract<55:48>(v2050)
  t143 = extract<47:40>(v2050)
  t144 = extract<39:32>(v2050)
  t145 = extract<31:24>(v2050)
  t146 = extract<23:16>(v2050)
  t147 = extract<15:8>(v2050)
  t148 = extract<63:56>(v2054)
  t149 = extract<55:48>(v2054)
  t150 = extract<47:40>(v2054)
  t151 = extract<39:32>(v2054)
  t152 = extract<31:24>(v2054)
  t153 = extract<23:16>(v2054)
  t154 = extract<15:8>(v2054)
  t155 = extract<63:56>(v2058)
  t156 = extract<55:48>(v2058)
  t157 = extract<47:40>(v2058)
  t158 = extract<39:32>(v2058)
  t159 = extract<31:24>(v2058)
  t160 = extract<23:16>(v2058)
  t161 = extract<15:8>(v2058)
  t162 = extract<63:56>(v2056)
  t163 = extract<55:48>(v2056)
  t164 = extract<47:40>(v2056)
  t165 = extract<39:32>(v2056)
  t166 = extract<31:24>(v2056)
  t167 = extract<23:16>(v2056)
  t168 = extract<15:8>(v2056)
  t169 = extract<63:56>(v2051)
  t170 = extract<55:48>(v2051)
  t171 = extract<47:40>(v2051)
  t172 = extract<39:32>(v2051)
  t173 = extract<31:24>(v2051)
  t174 = extract<23:16>(v2051)
  t175 = extract<15:8>(v2051)
  t176 = extract<63:56>(v2053)
  t177 = extract<55:48>(v2053)
  t178 = extract<47:40>(v2053)
  t179 = extract<39:32>(v2053)
  t180 = extract<31:24>(v2053)
  t181 = extract<23:16>(v2053)
  t182 = extract<15:8>(v2053)
  t183 = extract<63:56>(v2055)
  t184 = extract<55:48>(v2055)
  t185 = extract<47:40>(v2055)
  t186 = extract<39:32>(v2055)
  t187 = extract<31:24>(v2055)
  t188 = extract<23:16>(v2055)
  t189 = extract<15:8>(v2055)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v2403)
  t198 = extract<55:48>(v2403)
  t199 = extract<47:40>(v2403)
  t200 = extract<39:32>(v2403)
  t201 = extract<31:24>(v2403)
  t202 = extract<23:16>(v2403)
  t203 = extract<15:8>(v2403)
  t204 = extract<63:56>(v2059)
  t205 = extract<55:48>(v2059)
  t206 = extract<47:40>(v2059)
  t207 = extract<39:32>(v2059)
  t208 = extract<31:24>(v2059)
  t209 = extract<23:16>(v2059)
  t210 = extract<15:8>(v2059)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v2846)
  t219 = extract<55:48>(v2846)
  t220 = extract<47:40>(v2846)
  t221 = extract<39:32>(v2846)
  t222 = extract<31:24>(v2846)
  t223 = extract<23:16>(v2846)
  t224 = extract<15:8>(v2846)
  t225 = (v5104 - v5111)
  t226 = extract<63:56>(v5225)
  t227 = extract<55:48>(v5225)
  t228 = extract<47:40>(v5225)
  t229 = extract<39:32>(v5225)
  t230 = extract<31:24>(v5225)
  t231 = extract<23:16>(v5225)
  t232 = extract<15:8>(v5225)
  t233 = extract<63:56>(v5623)
  t234 = extract<55:48>(v5623)
  t235 = extract<47:40>(v5623)
  t236 = extract<39:32>(v5623)
  t237 = extract<31:24>(v5623)
  t238 = extract<23:16>(v5623)
  t239 = extract<15:8>(v5623)
  t240 = extract<63:56>(v5636)
  t241 = extract<55:48>(v5636)
  t242 = extract<47:40>(v5636)
  t243 = extract<39:32>(v5636)
  t244 = extract<31:24>(v5636)
  t245 = extract<23:16>(v5636)
  t246 = extract<15:8>(v5636)
  t247 = extract<63:56>(v5662)
  t248 = extract<55:48>(v5662)
  t249 = extract<47:40>(v5662)
  t250 = extract<39:32>(v5662)
  t251 = extract<31:24>(v5662)
  t252 = extract<23:16>(v5662)
  t253 = extract<15:8>(v5662)
  t254 = extract<63:56>(v5675)
  t255 = extract<55:48>(v5675)
  t256 = extract<47:40>(v5675)
  t257 = extract<39:32>(v5675)
  t258 = extract<31:24>(v5675)
  t259 = extract<23:16>(v5675)
  t260 = extract<15:8>(v5675)
  t261 = extract<63:56>(v5688)
  t262 = extract<55:48>(v5688)
  t263 = extract<47:40>(v5688)
  t264 = extract<39:32>(v5688)
  t265 = extract<31:24>(v5688)
  t266 = extract<23:16>(v5688)
  t267 = extract<15:8>(v5688)
  t268 = extract<63:56>(v5701)
  t269 = extract<55:48>(v5701)
  t270 = extract<47:40>(v5701)
  t271 = extract<39:32>(v5701)
  t272 = extract<31:24>(v5701)
  t273 = extract<23:16>(v5701)
  t274 = extract<15:8>(v5701)
  t275 = extract<31:0>((0x1 + v6272))
  t276 = extract<63:56>(v6287)
  t277 = extract<55:48>(v6287)
  t278 = extract<47:40>(v6287)
  t279 = extract<39:32>(v6287)
  t280 = extract<31:24>((0x1 + v6272))
  t281 = extract<23:16>((0x1 + v6272))
  t282 = extract<15:8>((0x1 + v6272))
  t283 = extract<63:56>(v6272)
  t284 = extract<55:48>(v6272)
  t285 = extract<47:40>(v6272)
  t286 = extract<39:32>(v6272)
  t287 = extract<31:24>(v6272)
  t288 = extract<23:16>(v6272)
  t289 = extract<15:8>(v6272)
  t290 = (extract<31:0>(v6276) & v6286)
  t291 = extract<31:0>(v6442)
  t292 = (v6449 | extract<31:0>(v6435))
  t293 = (v6407 - v6414)
  t294 = (v6421 - v6414)
  t295 = (v6428 - v6494)
  t296 = ((extract<31:0>(v6492) + v6452) + zext<?>(v6503))
  t297 = (extract<31:0>(v6442) + extract<31:0>(v6435))
  t298 = (v6428 - v6421)
  t299 = ((v6518 + extract<31:0>(v6475)) + zext<?>(v6529))
  t300 = (v6535 - v6509)
  t301 = extract<63:56>(v6808)
  t302 = extract<55:48>(v6808)
  t303 = extract<47:40>(v6808)
  t304 = extract<39:32>(v6808)
  t305 = extract<31:24>(v6808)
  t306 = extract<23:16>(v6808)
  t307 = extract<15:8>(v6808)
  t308 = extract<63:56>(v7308)
  t309 = extract<55:48>(v7308)
  t310 = extract<47:40>(v7308)
  t311 = extract<39:32>(v7308)
  t312 = extract<31:24>(v7308)
  t313 = extract<23:16>(v7308)
  t314 = extract<15:8>(v7308)
  t315 = extract<63:56>(v7441)
  t316 = extract<55:48>(v7441)
  t317 = extract<47:40>(v7441)
  t318 = extract<39:32>(v7441)
  t319 = extract<31:24>(v7441)
  t320 = extract<23:16>(v7441)
  t321 = extract<15:8>(v7441)
  t322 = extract<63:56>(v7470)
  t323 = extract<55:48>(v7470)
  t324 = extract<47:40>(v7470)
  t325 = extract<39:32>(v7470)
  t326 = extract<31:24>(v7470)
  t327 = extract<23:16>(v7470)
  t328 = extract<15:8>(v7470)
  t329 = extract<63:56>(v7758)
  t330 = extract<55:48>(v7758)
  t331 = extract<47:40>(v7758)
  t332 = extract<39:32>(v7758)
  t333 = extract<31:24>(v7758)
  t334 = extract<23:16>(v7758)
  t335 = extract<15:8>(v7758)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14136a23c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408adaf7: mov rbp, rsp
    rbp = v2809;

    // 0x1408adb01: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1408adb10: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1408adb18: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1408adb27: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x1408adb55: mov rsi, rcx
    rsi = v2892;

    // 0x1408adb83: imul rax, rsi
    rax = v2936;

    // 0x1408adbb8: sub r9, rcx
    r9 = t1;

    // 0x1408adbbb: sub r9, rax
    r9 = t2;

    // 0x1408adbc2: add r9, rax
    r9 = v2944;

    // 0x1408adbf0: mov rdi, rcx
    rdi = v3083;

    // 0x1408adbf7: mov rsi, r10
    rsi = v2844;

    // 0x1408adc08: mov rax, rsi
    rax = v3100;

    // 0x1408adc0e: mov rcx, rax
    rcx = v3111;

    // 0x1408adc5f: mov rdi, rax
    rdi = v3169;

    // 0x1408adc62: add rdi, rcx
    rdi = v3116;

    // 0x1408adc95: mov rax, rdi
    rax = v3228;

    // 0x1408adca0: mov r11, rdi
    r11 = v3228;

    // 0x1408adcd8: mov r10, rdi
    r10 = v3228;

    // 0x1408adce7: mov rcx, rdi
    rcx = v3228;

    // 0x1408add2e: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x1408add40: mov rdx, rsi
    rdx = v3588;

    // 0x1408add4a: mov rcx, rdx
    rcx = v3601;

    // 0x1408add51: mov r9, rdx
    r9 = v3601;

    // 0x1408add68: mov r10, rsi
    r10 = v3588;

    // 0x1408add72: mov rcx, r10
    rcx = v3648;

    // 0x1408add79: mov r8, r10
    r8 = v3648;

    // 0x1408add9d: mov r11, rax
    r11 = v3692;

    // 0x1408adda7: mov rcx, r11
    rcx = v3705;

    // 0x1408addae: mov r10, r11
    r10 = v3705;

    // 0x1408addc2: mov r14, rax
    r14 = v3692;

    // 0x1408addcc: mov rcx, r14
    rcx = v3745;

    // 0x1408addd3: mov r15, r14
    r15 = v3745;

    // 0x1408ade05: mov rbx, rax
    rbx = v3692;

    // 0x1408ade0f: mov rcx, rbx
    rcx = v3823;

    // 0x1408ade16: mov r14, rbx
    r14 = v3823;

    // 0x1408ade5f: add rdx, rdi
    rdx = v3581;

    // 0x1408ade91: mov rbx, rax
    rbx = v3692;

    // 0x1408ade9b: mov rcx, rbx
    rcx = v3993;

    // 0x1408adea2: mov r15, rbx
    r15 = v3993;

    // 0x1408aded5: mov r14, rsi
    r14 = v3588;

    // 0x1408adedf: mov rcx, r14
    rcx = v4077;

    // 0x1408adee6: mov r10, r14
    r10 = v4077;

    // 0x1408adf04: mov r14, rsi
    r14 = v3588;

    // 0x1408adf0e: mov rcx, r14
    rcx = v4135;

    // 0x1408adf15: mov r15, r14
    r15 = v4135;

    // 0x1408adf5e: mov rcx, rsi
    rcx = v4225;

    // 0x1408adf65: mov r14, rsi
    r14 = v4225;

    // 0x1408adf91: mov rdi, rcx
    rdi = v4286;

    // 0x1408adf9e: mov r9, rax
    r9 = v3692;

    // 0x1408adfa8: mov rcx, r9
    rcx = v4306;

    // 0x1408adfaf: mov r10, r9
    r10 = v4306;

    // 0x1408adfd0: mov r11, rax
    r11 = v3692;

    // 0x1408adfda: mov rcx, r11
    rcx = v4375;

    // 0x1408adfe1: mov rsi, r11
    rsi = v4375;

    // 0x1408ae00c: mov rbx, rax
    rbx = v3692;

    // 0x1408ae016: mov rcx, rbx
    rcx = v4442;

    // 0x1408ae01d: mov r10, rbx
    r10 = v4442;

    // 0x1408ae03b: mov rbx, rax
    rbx = v3692;

    // 0x1408ae045: mov rcx, rbx
    rcx = v4500;

    // 0x1408ae04c: mov r14, rbx
    r14 = v4500;

    // 0x1408ae081: mov r8, qword ptr [rbp - 0x28]
    r8 = v2892;

    // 0x1408ae095: sub r9, rdx
    r9 = v4587;

    // 0x1408ae09f: imul r9, rdi
    r9 = v4589;

    // 0x1408ae0bd: mov rcx, rax
    rcx = v4639;

    // 0x1408ae0c4: mov r11, rax
    r11 = v4639;

    // 0x1408ae0cb: shr r11, cl
    r11 = v4654;

    // 0x1408ae0df: add r9, rdx
    r9 = v4610;

    // 0x1408ae0f6: add rax, r9
    rax = v4704;

    // 0x1408ae0f9: mov rsi, rax
    rsi = v4734;

    // 0x1408ae0fc: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1408ae10e: mov rdi, r11
    rdi = v4744;

    // 0x1408ae111: xor rdi, rdx
    rdi = t3;

    // 0x1408ae114: imul rdi, rdx
    rdi = t4;

    // 0x1408ae118: mov rcx, rdi
    rcx = v4757;

    // 0x1408ae11b: shr rcx, 0x3c
    rcx = t5;

    // 0x1408ae11f: mov rax, rdi
    rax = v4757;

    // 0x1408ae122: shr rax, 0x20
    rax = t6;

    // 0x1408ae126: shr rax, cl
    rax = t7;

    // 0x1408ae129: xor rax, rdi
    rax = t8;

    // 0x1408ae136: mov r9, r11
    r9 = v4744;

    // 0x1408ae139: xor r9, rdi
    r9 = t9;

    // 0x1408ae13c: imul r9, rdi
    r9 = t10;

    // 0x1408ae140: mov rcx, r9
    rcx = v4804;

    // 0x1408ae143: shr rcx, 0x3c
    rcx = t11;

    // 0x1408ae147: mov r10, r9
    r10 = v4804;

    // 0x1408ae14a: shr r10, 0x20
    r10 = t12;

    // 0x1408ae14e: shr r10, cl
    r10 = t13;

    // 0x1408ae151: imul rax, rdx
    rax = t14;

    // 0x1408ae155: xor r10, r9
    r10 = t15;

    // 0x1408ae158: imul r10, rdi
    r10 = t16;

    // 0x1408ae16f: mov r8, qword ptr [rbp - 0x10]
    r8 = v2995;

    // 0x1408ae183: mov r14, rsi
    r14 = v4742;

    // 0x1408ae194: mov rbx, rdx
    rbx = v4908;

    // 0x1408ae197: xor r10, rax
    r10 = t17;

    // 0x1408ae1a6: xor rdx, r10
    rdx = t18;

    // 0x1408ae1a9: setne cl
    rcx = t19;

    // 0x1408ae1bd: mov r9, r11
    r9 = v4744;

    // 0x1408ae1c0: xor r9, rdi
    r9 = t20;

    // 0x1408ae1c3: imul r9, rdi
    r9 = t21;

    // 0x1408ae1c7: mov rcx, r9
    rcx = v4961;

    // 0x1408ae1ca: shr rcx, 0x3c
    rcx = t22;

    // 0x1408ae1ce: mov r10, r9
    r10 = v4961;

    // 0x1408ae1d1: shr r10, 0x20
    r10 = t23;

    // 0x1408ae1d5: shr r10, cl
    r10 = t24;

    // 0x1408ae1d8: xor r10, r9
    r10 = t25;

    // 0x1408ae1db: imul r10, rdi
    r10 = t26;

    // 0x1408ae1df: xor r10, rax
    r10 = t27;

    // 0x1408ae1ee: xor rcx, r10
    rcx = t28;

    // 0x1408ae1f1: setne sil
    rsi = t29;

    // 0x1408ae1fc: or rcx, rdx
    rcx = t30;

    // 0x1408ae1ff: sete dl
    rdx = t31;

    // 0x1408ae202: and dl, r8b
    rdx = t32;

    // 0x1408ae20f: mov r8, r11
    r8 = v4744;

    // 0x1408ae212: xor r8, rdi
    r8 = t33;

    // 0x1408ae215: imul r8, rdi
    r8 = t34;

    // 0x1408ae219: mov rcx, r8
    rcx = v5064;

    // 0x1408ae21c: shr rcx, 0x3c
    rcx = t35;

    // 0x1408ae220: mov r9, r8
    r9 = v5064;

    // 0x1408ae223: shr r9, 0x20
    r9 = t36;

    // 0x1408ae227: shr r9, cl
    r9 = t37;

    // 0x1408ae22a: xor r9, r8
    r9 = t38;

    // 0x1408ae22d: imul r9, rdi
    r9 = t39;

    // 0x1408ae231: xor r9, rax
    r9 = t40;

    // 0x1408ae245: setne sil
    rsi = t41;

    // 0x1408ae250: sete dil
    rdi = t42;

    // 0x1408ae254: mov rsi, rdi
    rsi = v5148;

    // 0x1408ae261: mov r8, r11
    r8 = v4744;

    // 0x1408ae264: xor r8, rdi
    r8 = t43;

    // 0x1408ae267: imul r8, rdi
    r8 = t44;

    // 0x1408ae26b: mov rcx, r8
    rcx = v5163;

    // 0x1408ae26e: shr rcx, 0x3c
    rcx = t45;

    // 0x1408ae272: mov r9, r8
    r9 = v5163;

    // 0x1408ae275: shr r9, 0x20
    r9 = t46;

    // 0x1408ae279: shr r9, cl
    r9 = t47;

    // 0x1408ae281: mov rdx, rsi
    rdx = v5194;

    // 0x1408ae28b: xor r9, r8
    r9 = t48;

    // 0x1408ae28e: imul r9, rdi
    r9 = t49;

    // 0x1408ae292: xor r9, rax
    r9 = t50;

    // 0x1408ae299: mov rax, r9
    rax = v5225;

    // 0x1408ae29c: sub rax, r14
    rax = t51;

    // 0x1408ae29f: mov r15, r14
    r15 = v4893;

    // 0x1408ae2a2: sub rax, rbx
    rax = v5245;

    // 0x1408ae2a5: mov r14, rbx
    r14 = v4912;

    // 0x1408ae2b9: add rbx, rax
    rbx = t52;

    // 0x1408ae2bc: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2755;

    // 0x1408ae2ce: mov rdi, r9
    rdi = v5286;

    // 0x1408ae2d8: mov rcx, rdi
    rcx = v5299;

    // 0x1408ae2df: mov rsi, rdi
    rsi = v5299;

    // 0x1408ae2f6: mov r8, r9
    r8 = v5286;

    // 0x1408ae300: mov rcx, r8
    rcx = v5346;

    // 0x1408ae307: mov r10, r8
    r10 = v5346;

    // 0x1408ae331: add rcx, r15
    rcx = v5253;

    // 0x1408ae338: mov r14, r15
    r14 = v5253;

    // 0x1408ae33b: mov rdx, r12
    rdx = v2673;

    // 0x1408ae373: mov rdi, r9
    rdi = v5286;

    // 0x1408ae37d: mov rcx, rdi
    rcx = v5496;

    // 0x1408ae384: mov r8, rdi
    r8 = v5496;

    // 0x1408ae3b3: mov r8, r9
    r8 = v5286;

    // 0x1408ae3bd: mov rcx, r8
    rcx = v5568;

    // 0x1408ae3c4: mov r10, r8
    r10 = v5568;

    // 0x1408ae3d5: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1408ae3df: mov r15, qword ptr [rdx + 8]
    r15 = v2048;

    // 0x1408ae3e3: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1408ae3ee: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x1408ae3f6: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x1408ae404: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x1408ae412: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1408ae420: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x1408ae42e: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1408ae43c: mov rcx, qword ptr [rdx + 0x198]
    rcx = v2729;

    // 0x1408ae447: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3184;

    // 0x1408ae44b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3211;

    // 0x1408ae44f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3919;

    // 0x1408ae481: mov r10, r11
    r10 = v4744;

    // 0x1408ae484: xor r10, r8
    r10 = t53;

    // 0x1408ae487: imul r10, r8
    r10 = t54;

    // 0x1408ae48b: mov rcx, r10
    rcx = v5803;

    // 0x1408ae48e: shr rcx, 0x3c
    rcx = t55;

    // 0x1408ae492: mov rax, r10
    rax = v5803;

    // 0x1408ae495: shr rax, 0x20
    rax = t56;

    // 0x1408ae499: shr rax, cl
    rax = t57;

    // 0x1408ae4a6: mov r13, r11
    r13 = v4744;

    // 0x1408ae4a9: xor r13, rdi
    r13 = t58;

    // 0x1408ae4ac: imul r13, rdi
    r13 = t59;

    // 0x1408ae4b0: mov rcx, r13
    rcx = v5843;

    // 0x1408ae4b3: shr rcx, 0x3c
    rcx = t60;

    // 0x1408ae4b7: mov rdx, r13
    rdx = v5843;

    // 0x1408ae4ba: shr rdx, 0x20
    rdx = t61;

    // 0x1408ae4be: shr rdx, cl
    rdx = t62;

    // 0x1408ae4c1: xor rax, r10
    rax = t63;

    // 0x1408ae4c4: imul rax, r8
    rax = t64;

    // 0x1408ae4c8: xor rdx, r13
    rdx = t65;

    // 0x1408ae4cb: imul rdx, rdi
    rdx = t66;

    // 0x1408ae4cf: xor rax, rdx
    rax = t67;

    // 0x1408ae4dc: xor rdi, rax
    rdi = t68;

    // 0x1408ae4e9: mov r8, r11
    r8 = v4744;

    // 0x1408ae4ec: xor r8, rax
    r8 = t69;

    // 0x1408ae4ef: imul r8, rax
    r8 = t70;

    // 0x1408ae4f3: mov rcx, r8
    rcx = v5921;

    // 0x1408ae4f6: shr rcx, 0x3c
    rcx = t71;

    // 0x1408ae4fa: mov r10, r8
    r10 = v5921;

    // 0x1408ae4fd: shr r10, 0x20
    r10 = t72;

    // 0x1408ae501: shr r10, cl
    r10 = t73;

    // 0x1408ae504: xor r10, r8
    r10 = t74;

    // 0x1408ae507: imul r10, rax
    r10 = t75;

    // 0x1408ae50b: xor r10, rdx
    r10 = t76;

    // 0x1408ae518: xor rax, r10
    rax = t77;

    // 0x1408ae51b: or rax, rdi
    rax = t78;

    // 0x1408ae528: xor r11, rdi
    r11 = t79;

    // 0x1408ae52b: imul r11, rdi
    r11 = t80;

    // 0x1408ae52f: mov rcx, r11
    rcx = v5993;

    // 0x1408ae532: shr rcx, 0x3c
    rcx = t81;

    // 0x1408ae536: mov r8, r11
    r8 = v5993;

    // 0x1408ae539: shr r8, 0x20
    r8 = t82;

    // 0x1408ae53d: shr r8, cl
    r8 = t83;

    // 0x1408ae540: xor r8, r11
    r8 = t84;

    // 0x1408ae543: imul r8, rdi
    r8 = t85;

    // 0x1408ae547: xor r8, rdx
    r8 = t86;

    // 0x1408ae554: xor rcx, r8
    rcx = t87;

    // 0x1408ae557: or rcx, rax
    rcx = t88;

    // 0x1408ae55a: setne al
    rax = t89;

    // 0x1408ae568: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5779;

    // 0x1408ae583: mov rcx, r9
    rcx = v6110;

    // 0x1408ae58a: mov rdx, r9
    rdx = v6110;

    // 0x1408ae591: shr rdx, cl
    rdx = v6125;

    // 0x1408ae5a2: mov rax, rdx
    rax = v6150;

    // 0x1408ae5a8: sub rax, qword ptr [rbp - 0xe0]
    rax = v6170;

    // 0x1408ae5af: sub rax, qword ptr [rbp - 0xe8]
    rax = v6178;

    // 0x1408ae5b6: sub rax, r12
    rax = v6186;

    // 0x1408ae5c6: mov rax, qword ptr [rbp - 0x20]
    rax = v5416;

    // 0x1408ae5d1: add rax, r12
    rax = v6214;

    // 0x1408ae5d8: add rax, rcx
    rax = v6222;

    // 0x1408ae5e9: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t90;

    // 0x1408ae5f1: mov rax, rcx
    rax = v6255;

    // 0x1408ae5f4: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5623;

    // 0x1408ae5fb: or rax, r8
    rax = t91;

    // 0x1408ae5fe: lea rdx, [rcx + r8]
    rdx = t92;

    // 0x1408ae602: mov rsi, rcx
    rsi = v6255;

    // 0x1408ae605: mov rcx, rdx
    rcx = v6270;

    // 0x1408ae608: sub rdx, rax
    rdx = t93;

    // 0x1408ae60b: mov r14, rdx
    r14 = v6276;

    // 0x1408ae60e: lea edi, [rsi + 1]
    rdi = t94;

    // 0x1408ae615: mov r10, rsi
    r10 = v6272;

    // 0x1408ae61c: lea rax, [rdi + rdx]
    rax = t95;

    // 0x1408ae620: and edx, edi
    rdx = t96;

    // 0x1408ae622: mov r9, rax
    r9 = v6313;

    // 0x1408ae625: sub rax, rdx
    rax = t97;

    // 0x1408ae635: mov r12, qword ptr [rbp - 0x78]
    r12 = v3228;

    // 0x1408ae639: sub r15, r12
    r15 = v5621;

    // 0x1408ae64a: or rdx, qword ptr [rbp - 0x38]
    rdx = v4668;

    // 0x1408ae663: mov rdi, r8
    rdi = v6261;

    // 0x1408ae666: and rdi, rsi
    rdi = t98;

    // 0x1408ae669: and rcx, rsi
    rcx = t99;

    // 0x1408ae66c: and r14, rsi
    r14 = t100;

    // 0x1408ae66f: and r9, rsi
    r9 = t101;

    // 0x1408ae672: shr r8, 0x27
    r8 = t102;

    // 0x1408ae676: shr r10, 0x27
    r10 = t103;

    // 0x1408ae67a: mov ebx, r10d
    rbx = t104;

    // 0x1408ae67d: or ebx, r8d
    rbx = t105;

    // 0x1408ae686: seta r11b
    r11 = t106;

    // 0x1408ae68f: seta dil
    rdi = t107;

    // 0x1408ae693: and rax, rsi
    rax = t108;

    // 0x1408ae699: adc edi, ebx
    rdi = t109;

    // 0x1408ae69b: add r10d, r8d
    r10 = t110;

    // 0x1408ae6a1: adc r10d, r11d
    r10 = t111;

    // 0x1408ae6a4: sub r10d, edi
    r10 = t112;

    // 0x1408ae6ab: shl r10, 0x27
    r10 = t113;

    // 0x1408ae6af: sub rax, rcx
    rax = v6494;

    // 0x1408ae6b2: add rax, r10
    rax = t114;

    // 0x1408ae6b5: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4895;

    // 0x1408ae6c0: add rdx, rax
    rdx = v6580;

    // 0x1408ae6c3: sub r15, rdx
    r15 = v6346;

    // 0x1408ae6c6: mov rdx, r15
    rdx = v6592;

    // 0x1408ae6c9: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5194;

    // 0x1408ae6d4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5714;

    // 0x1408ae6d8: sub rdi, rcx
    rdi = v6608;

    // 0x1408ae6db: sub rdi, rdx
    rdi = v6610;

    // 0x1408ae6de: sub rdi, rax
    rdi = v6618;

    // 0x1408ae6e1: add rax, rcx
    rax = v6553;

    // 0x1408ae6e4: sub r15, rdx
    r15 = v6592;

    // 0x1408ae6e7: add rax, rdx
    rax = v6604;

    // 0x1408ae6ef: sub r15, rdi
    r15 = v6642;

    // 0x1408ae6f2: add rax, rdi
    rax = v6658;

    // 0x1408ae6f5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6083;

    // 0x1408ae6fd: add rax, r15
    rax = v6680;

    // 0x1408ae70a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6234;

    // 0x1408ae71c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5437;

    // 0x1408ae734: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2859;

    // 0x1408ae73e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5636;

    // 0x1408ae742: sub rdx, rax
    rdx = t115;

    // 0x1408ae74f: add rcx, rdx
    rcx = t116;

    // 0x1408ae752: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3053;

    // 0x1408ae759: or rdx, r13
    rdx = v6778;

    // 0x1408ae75c: or rdx, rdi
    rdx = v6780;

    // 0x1408ae75f: imul rdx, rcx
    rdx = v6770;

    // 0x1408ae770: add rcx, rdx
    rcx = t117;

    // 0x1408ae781: mov rax, r8
    rax = v6749;

    // 0x1408ae79b: mov rdi, rdx
    rdi = v6838;

    // 0x1408ae79e: mov r13, qword ptr [rbp - 0x60]
    r13 = v4335;

    // 0x1408ae7a6: mov r8, rcx
    r8 = v6860;

    // 0x1408ae7b6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5649;

    // 0x1408ae7bd: mov rax, qword ptr [rbp - 0xa0]
    rax = v5608;

    // 0x1408ae7f9: add r13, rcx
    r13 = v6875;

    // 0x1408ae80a: sub rcx, r8
    rcx = v6945;

    // 0x1408ae81a: mov r11, rdx
    r11 = v6974;

    // 0x1408ae824: sub r10, rax
    r10 = v6984;

    // 0x1408ae82b: add r10, rax
    r10 = v6902;

    // 0x1408ae82e: mov rax, qword ptr [rbp - 0x68]
    rax = v5225;

    // 0x1408ae832: sub rax, qword ptr [rbp - 0xc8]
    rax = t118;

    // 0x1408ae843: add rdx, rax
    rdx = t119;

    // 0x1408ae850: add rax, r15
    rax = v7026;

    // 0x1408ae853: imul rax, qword ptr [rbp - 0x80]
    rax = v7028;

    // 0x1408ae878: mov rax, qword ptr [rbp - 0x108]
    rax = v5662;

    // 0x1408ae87f: sub rax, qword ptr [rbp - 0x30]
    rax = t120;

    // 0x1408ae88b: lea rcx, [r8 + rdi]
    rcx = v6856;

    // 0x1408ae88f: add rcx, r11
    rcx = v7109;

    // 0x1408ae8a3: mov rdi, r9
    rdi = v6602;

    // 0x1408ae8aa: mov r11, r10
    r11 = v6998;

    // 0x1408ae8b0: mov r9, r11
    r9 = v7148;

    // 0x1408ae8cf: sub r15, r12
    r15 = v7051;

    // 0x1408ae8ea: sub r15, rcx
    r15 = v7195;

    // 0x1408ae902: or rdi, qword ptr [rbp - 0x28]
    rdi = v5449;

    // 0x1408ae906: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6354;

    // 0x1408ae90a: or rcx, qword ptr [rbp - 0xd8]
    rcx = v2965;

    // 0x1408ae911: or rcx, rdi
    rcx = v7270;

    // 0x1408ae914: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6083;

    // 0x1408ae918: or rcx, rbx
    rcx = v7277;

    // 0x1408ae91f: imul rax, rcx
    rax = v7086;

    // 0x1408ae923: add rax, qword ptr [rbp - 0x30]
    rax = t121;

    // 0x1408ae927: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5437;

    // 0x1408ae936: mov rax, qword ptr [rbp - 0xd0]
    rax = v2844;

    // 0x1408ae93d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3581;

    // 0x1408ae947: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6381;

    // 0x1408ae952: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3896;

    // 0x1408ae959: sub rcx, rsi
    rcx = v7347;

    // 0x1408ae964: add rdx, rsi
    rdx = v7331;

    // 0x1408ae967: sub rax, rsi
    rax = v7333;

    // 0x1408ae96a: add rdx, rcx
    rdx = v7361;

    // 0x1408ae96d: sub rax, rcx
    rax = v7369;

    // 0x1408ae970: or rdi, rbx
    rdi = v7284;

    // 0x1408ae977: add rax, rdx
    rax = v7377;

    // 0x1408ae982: mov rax, qword ptr [rbp - 0x148]
    rax = v2846;

    // 0x1408ae989: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5688;

    // 0x1408ae990: sub rcx, rax
    rcx = t122;

    // 0x1408ae993: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7286;

    // 0x1408ae997: imul rcx, rsi
    rcx = v7427;

    // 0x1408ae99b: add rcx, rax
    rcx = t123;

    // 0x1408ae9b0: imul rax, qword ptr [rbp - 0xc0]
    rax = t124;

    // 0x1408ae9b8: imul rax, rsi
    rax = v7462;

    // 0x1408ae9bc: add rax, qword ptr [rbp - 0x58]
    rax = t125;

    // 0x1408ae9d9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5675;

    // 0x1408ae9e0: sub rcx, qword ptr [rbp - 0x40]
    rcx = t126;

    // 0x1408ae9e4: add rcx, rax
    rcx = t127;

    // 0x1408ae9e7: sub rcx, qword ptr [rbp - 0x48]
    rcx = v7508;

    // 0x1408ae9eb: sub rcx, qword ptr [rbp - 0x60]
    rcx = v7516;

    // 0x1408ae9ef: sub rcx, r8
    rcx = v7524;

    // 0x1408ae9fc: add rax, rcx
    rax = t128;

    // 0x1408ae9ff: add r8, qword ptr [rbp - 0x68]
    r8 = v7111;

    // 0x1408aea03: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5449;

    // 0x1408aea0b: add r8, rax
    r8 = v7550;

    // 0x1408aea2c: add rax, rdx
    rax = v7584;

    // 0x1408aea37: sub r11, r14
    r11 = v7148;

    // 0x1408aea45: sub r9, r14
    r9 = v7158;

    // 0x1408aea48: sub r9, r11
    r9 = v7635;

    // 0x1408aea58: add r10, qword ptr [rbp - 0x50]
    r10 = v6879;

    // 0x1408aea5c: add r10, r14
    r10 = v7661;

    // 0x1408aea5f: add r10, r11
    r10 = v7669;

    // 0x1408aea73: add rax, r9
    rax = v7687;

    // 0x1408aea7e: mov rax, qword ptr [rbp - 0x120]
    rax = v5135;

    // 0x1408aea85: or rax, qword ptr [rbp - 0xd8]
    rax = t129;

    // 0x1408aea8c: or rax, qword ptr [rbp - 0x130]
    rax = t130;

    // 0x1408aea93: or rax, qword ptr [rbp - 0x128]
    rax = t131;

    // 0x1408aea9a: or rax, rbx
    rax = v7734;

    // 0x1408aea9d: mov rcx, rax
    rcx = v7741;

    // 0x1408aeaaa: imul rax, rcx
    rax = t132;

    // 0x1408aeab8: add rcx, rax
    rcx = t133;

    // 0x1408aeac3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3938;

    // 0x1408aeaca: mov rax, qword ptr [rbp - 0x70]
    rax = v6150;

    // 0x1408aead1: mov r8, qword ptr [rbp - 0x78]
    r8 = v7180;

    // 0x1408aead5: sub rax, r8
    rax = v7781;

    // 0x1408aead8: mov rdx, rax
    rdx = v7791;

    // 0x1408aeaef: add rcx, r8
    rcx = v7811;

    // 0x1408aeaf2: mov rdx, rcx
    rdx = v7819;

    // 0x1408aeb06: add rcx, rax
    rcx = v7831;

    // 0x1408aeb11: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7246;

    // 0x1408aeb15: sub r15, rdx
    r15 = v7228;

    // 0x1408aeb29: sub r15, rax
    r15 = v7864;

    // 0x1408aeb44: add r13, qword ptr [rbp - 0x38]
    r13 = v7908;

    // 0x1408aeb48: add r13, qword ptr [rbp - 0x90]
    r13 = v7916;

    // 0x1408aeb4f: add r13, rdx
    r13 = v7924;

    // 0x1408aeb52: add r13, rax
    r13 = v7932;

    // 0x1408aeb55: add r13, r15
    r13 = v7940;

    // 0x1408aeb70: pop rbp
    rbp = v2057;

    // 0x1403c9862: mov rsp, r12
    rsp = v7316;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6684;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6808;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7308;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7404;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7441;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c9872: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t134;
    *(uint8_t*)0x7fff001fee4e = t135;
    *(uint8_t*)0x7fff001fee4d = t136;
    *(uint8_t*)0x7fff001fee4c = t137;
    *(uint8_t*)0x7fff001fee4b = t138;
    *(uint8_t*)0x7fff001fee4a = t139;
    *(uint8_t*)0x7fff001fee49 = t140;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t141;
    *(uint8_t*)0x7fff001fee76 = t142;
    *(uint8_t*)0x7fff001fee75 = t143;
    *(uint8_t*)0x7fff001fee74 = t144;
    *(uint8_t*)0x7fff001fee73 = t145;
    *(uint8_t*)0x7fff001fee72 = t146;
    *(uint8_t*)0x7fff001fee71 = t147;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t148;
    *(uint8_t*)0x7fff001fee96 = t149;
    *(uint8_t*)0x7fff001fee95 = t150;
    *(uint8_t*)0x7fff001fee94 = t151;
    *(uint8_t*)0x7fff001fee93 = t152;
    *(uint8_t*)0x7fff001fee92 = t153;
    *(uint8_t*)0x7fff001fee91 = t154;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t155;
    *(uint8_t*)0x7fff001feece = t156;
    *(uint8_t*)0x7fff001feecd = t157;
    *(uint8_t*)0x7fff001feecc = t158;
    *(uint8_t*)0x7fff001feecb = t159;
    *(uint8_t*)0x7fff001feeca = t160;
    *(uint8_t*)0x7fff001feec9 = t161;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t169;
    *(uint8_t*)0x7fff001fef2e = t170;
    *(uint8_t*)0x7fff001fef2d = t171;
    *(uint8_t*)0x7fff001fef2c = t172;
    *(uint8_t*)0x7fff001fef2b = t173;
    *(uint8_t*)0x7fff001fef2a = t174;
    *(uint8_t*)0x7fff001fef29 = t175;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t176;
    *(uint8_t*)0x7fff001fef3e = t177;
    *(uint8_t*)0x7fff001fef3d = t178;
    *(uint8_t*)0x7fff001fef3c = t179;
    *(uint8_t*)0x7fff001fef3b = t180;
    *(uint8_t*)0x7fff001fef3a = t181;
    *(uint8_t*)0x7fff001fef39 = t182;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t183;
    *(uint8_t*)0x7fff001fef46 = t184;
    *(uint8_t*)0x7fff001fef45 = t185;
    *(uint8_t*)0x7fff001fef44 = t186;
    *(uint8_t*)0x7fff001fef43 = t187;
    *(uint8_t*)0x7fff001fef42 = t188;
    *(uint8_t*)0x7fff001fef41 = t189;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t190;
    *(uint8_t*)0x7fff001fef66 = t191;
    *(uint8_t*)0x7fff001fef65 = t192;
    *(uint8_t*)0x7fff001fef64 = t193;
    *(uint8_t*)0x7fff001fef63 = t194;
    *(uint8_t*)0x7fff001fef62 = t195;
    *(uint8_t*)0x7fff001fef61 = t196;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t197;
    *(uint8_t*)0x7fff001fef96 = t198;
    *(uint8_t*)0x7fff001fef95 = t199;
    *(uint8_t*)0x7fff001fef94 = t200;
    *(uint8_t*)0x7fff001fef93 = t201;
    *(uint8_t*)0x7fff001fef92 = t202;
    *(uint8_t*)0x7fff001fef91 = t203;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t204;
    *(uint8_t*)0x7fff001fef9e = t205;
    *(uint8_t*)0x7fff001fef9d = t206;
    *(uint8_t*)0x7fff001fef9c = t207;
    *(uint8_t*)0x7fff001fef9b = t208;
    *(uint8_t*)0x7fff001fef9a = t209;
    *(uint8_t*)0x7fff001fef99 = t210;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t211;
    *(uint8_t*)0x7fff001fefb6 = t212;
    *(uint8_t*)0x7fff001fefb5 = t213;
    *(uint8_t*)0x7fff001fefb4 = t214;
    *(uint8_t*)0x7fff001fefb3 = t215;
    *(uint8_t*)0x7fff001fefb2 = t216;
    *(uint8_t*)0x7fff001fefb1 = t217;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140468a88: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14136a24d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14136a25b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14136a26d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14136a27f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14136a294: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1408adaf6: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408adb09: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1408adb20: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t218;
    *(uint8_t*)0x7fff001fecee = t219;
    *(uint8_t*)0x7fff001feced = t220;
    *(uint8_t*)0x7fff001fecec = t221;
    *(uint8_t*)0x7fff001feceb = t222;
    *(uint8_t*)0x7fff001fecea = t223;
    *(uint8_t*)0x7fff001fece9 = t224;
    *(uint64_t*)0x7fff001fece8 = v2846;

    // 0x1408adb39: cmp r13, rax
    *(bytes<0>*)<sym> = 0x30fc2caed8305c21;

    // 0x1408adb4f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x30fc2caed8305c22;

    // 0x1408adb58: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x1408adb93: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe8863e209d70f1e5;

    // 0x1408adb9a: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2965;

    // 0x1408adbad: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe8863e209d70f1e6;

    // 0x1408adbb4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2995;

    // 0x1408adbd1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xad70031787f4f549;

    // 0x1408adbd7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3053;

    // 0x1408adbea: cmp r13, rax
    *(bytes<0>*)<sym> = 0xad70031787f4f54a;

    // 0x1408adbf3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3083;

    // 0x1408adc23: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2844;

    // 0x1408adc50: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3184;

    // 0x1408adc5b: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3211;

    // 0x1408adca3: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3228;

    // 0x1408adcb4: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408adcba: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x325fd7;

    // 0x1408add00: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408add0a: cmp eax, esi
    *(bytes<0>*)<sym> = 0xc85e;

    // 0x1408ade49: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xeb;
    *(uint8_t*)0x7fff001fecfe = 0x4b;
    *(uint8_t*)0x7fff001fecfd = 0x40;
    *(uint8_t*)0x7fff001fecfc = 0x64;
    *(uint8_t*)0x7fff001fecfb = 0x2f;
    *(uint8_t*)0x7fff001fecfa = 0x32;
    *(uint8_t*)0x7fff001fecf9 = 0x5f;
    *(uint64_t*)0x7fff001fecf8 = v3581;

    // 0x1408ade53: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x14;
    *(uint8_t*)0x7fff001fecf6 = 0xb4;
    *(uint8_t*)0x7fff001fecf5 = 0xbf;
    *(uint8_t*)0x7fff001fecf4 = 0x9b;
    *(uint8_t*)0x7fff001fecf3 = 0xd0;
    *(uint8_t*)0x7fff001fecf2 = 0xcd;
    *(uint8_t*)0x7fff001fecf1 = 0xa0;
    *(uint64_t*)0x7fff001fecf0 = v3896;

    // 0x1408ade62: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3919;

    // 0x1408ade69: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x73;
    *(uint8_t*)0x7fff001fed6e = 0xab;
    *(uint8_t*)0x7fff001fed6d = 0x68;
    *(uint8_t*)0x7fff001fed6c = 0x83;
    *(uint8_t*)0x7fff001fed6b = 0x19;
    *(uint8_t*)0x7fff001fed6a = 0x6e;
    *(uint8_t*)0x7fff001fed69 = 0xec;
    *(uint64_t*)0x7fff001fed68 = v3938;

    // 0x1408adec2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xab6af7a3ef61f2b7;

    // 0x1408adf83: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdc8305e8e1a1fd4f;

    // 0x1408adfbb: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4335;

    // 0x1408ae09b: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4597;

    // 0x1408ae0d1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4668;

    // 0x1408ae168: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x5c;
    *(uint8_t*)0x7fff001fed86 = 0x3b;
    *(uint8_t*)0x7fff001fed85 = 0xd;
    *(uint8_t*)0x7fff001fed84 = 0x19;
    *(uint8_t*)0x7fff001fed83 = 0x50;
    *(uint8_t*)0x7fff001fed82 = 0x89;
    *(uint8_t*)0x7fff001fed81 = 0xe2;
    *(uint64_t*)0x7fff001fed80 = v2859;

    // 0x1408ae189: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4895;

    // 0x1408ae1ac: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4937;

    // 0x1408ae1f5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5024;

    // 0x1408ae242: cmp r9, rcx
    *(bytes<0>*)<sym> = t225;

    // 0x1408ae249: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5135;

    // 0x1408ae284: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5194;

    // 0x1408ae295: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t226;
    *(uint8_t*)0x7fff001fedce = t227;
    *(uint8_t*)0x7fff001fedcd = t228;
    *(uint8_t*)0x7fff001fedcc = t229;
    *(uint8_t*)0x7fff001fedcb = t230;
    *(uint8_t*)0x7fff001fedca = t231;
    *(uint8_t*)0x7fff001fedc9 = t232;
    *(uint64_t*)0x7fff001fedc8 = v5225;

    // 0x1408ae2a8: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4912;

    // 0x1408ae320: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5390;

    // 0x1408ae334: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5416;

    // 0x1408ae34e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5449;

    // 0x1408ae363: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfc34b9a443a650cb;

    // 0x1408ae3a2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc53f901e7fdd34b1;

    // 0x1408ae3a5: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1408ae3ce: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v5437;

    // 0x1408ae3d8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x9c;
    *(uint8_t*)0x7fff001fed96 = 0x7f;
    *(uint8_t*)0x7fff001fed95 = 0x2c;
    *(uint8_t*)0x7fff001fed94 = 0xab;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x5;
    *(uint8_t*)0x7fff001fed91 = 0x56;
    *(uint64_t*)0x7fff001fed90 = v5608;

    // 0x1408ae3e7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t233;
    *(uint8_t*)0x7fff001fed46 = t234;
    *(uint8_t*)0x7fff001fed45 = t235;
    *(uint8_t*)0x7fff001fed44 = t236;
    *(uint8_t*)0x7fff001fed43 = t237;
    *(uint8_t*)0x7fff001fed42 = t238;
    *(uint8_t*)0x7fff001fed41 = t239;
    *(uint64_t*)0x7fff001fed40 = v5623;

    // 0x1408ae3f2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t240;
    *(uint8_t*)0x7fff001fedee = t241;
    *(uint8_t*)0x7fff001feded = t242;
    *(uint8_t*)0x7fff001fedec = t243;
    *(uint8_t*)0x7fff001fedeb = t244;
    *(uint8_t*)0x7fff001fedea = t245;
    *(uint8_t*)0x7fff001fede9 = t246;
    *(uint64_t*)0x7fff001fede8 = v5636;

    // 0x1408ae3fd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v5649;

    // 0x1408ae40b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t247;
    *(uint8_t*)0x7fff001fed2e = t248;
    *(uint8_t*)0x7fff001fed2d = t249;
    *(uint8_t*)0x7fff001fed2c = t250;
    *(uint8_t*)0x7fff001fed2b = t251;
    *(uint8_t*)0x7fff001fed2a = t252;
    *(uint8_t*)0x7fff001fed29 = t253;
    *(uint64_t*)0x7fff001fed28 = v5662;

    // 0x1408ae419: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t254;
    *(uint8_t*)0x7fff001fed1e = t255;
    *(uint8_t*)0x7fff001fed1d = t256;
    *(uint8_t*)0x7fff001fed1c = t257;
    *(uint8_t*)0x7fff001fed1b = t258;
    *(uint8_t*)0x7fff001fed1a = t259;
    *(uint8_t*)0x7fff001fed19 = t260;
    *(uint64_t*)0x7fff001fed18 = v5675;

    // 0x1408ae427: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t261;
    *(uint8_t*)0x7fff001fed26 = t262;
    *(uint8_t*)0x7fff001fed25 = t263;
    *(uint8_t*)0x7fff001fed24 = t264;
    *(uint8_t*)0x7fff001fed23 = t265;
    *(uint8_t*)0x7fff001fed22 = t266;
    *(uint8_t*)0x7fff001fed21 = t267;
    *(uint64_t*)0x7fff001fed20 = v5688;

    // 0x1408ae435: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t268;
    *(uint8_t*)0x7fff001fed76 = t269;
    *(uint8_t*)0x7fff001fed75 = t270;
    *(uint8_t*)0x7fff001fed74 = t271;
    *(uint8_t*)0x7fff001fed73 = t272;
    *(uint8_t*)0x7fff001fed72 = t273;
    *(uint8_t*)0x7fff001fed71 = t274;
    *(uint64_t*)0x7fff001fed70 = v5701;

    // 0x1408ae443: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5714;

    // 0x1408ae453: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v5731;

    // 0x1408ae46d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5461d6a405fa8b5;

    // 0x1408ae473: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5779;

    // 0x1408ae56e: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6083;

    // 0x1408ae59e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x9a;
    *(uint8_t*)0x7fff001fedc6 = 0xda;
    *(uint8_t*)0x7fff001fedc5 = 0xe0;
    *(uint8_t*)0x7fff001fedc4 = 0xc0;
    *(uint8_t*)0x7fff001fedc3 = 0xfd;
    *(uint8_t*)0x7fff001fedc2 = 0xb0;
    *(uint8_t*)0x7fff001fedc1 = 0x52;
    *(uint64_t*)0x7fff001fedc0 = v6150;

    // 0x1408ae5db: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6234;

    // 0x1408ae60e: lea edi, [rsi + 1]
    *(bytes<0>*)<sym> = t275;

    // 0x1408ae611: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t276;
    *(uint8_t*)0x7fff001fee06 = t277;
    *(uint8_t*)0x7fff001fee05 = t278;
    *(uint8_t*)0x7fff001fee04 = t279;
    *(uint8_t*)0x7fff001fee03 = t280;
    *(uint8_t*)0x7fff001fee02 = t281;
    *(uint8_t*)0x7fff001fee01 = t282;
    *(uint64_t*)0x7fff001fee00 = v6287;

    // 0x1408ae618: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t283;
    *(uint8_t*)0x7fff001fedde = t284;
    *(uint8_t*)0x7fff001feddd = t285;
    *(uint8_t*)0x7fff001feddc = t286;
    *(uint8_t*)0x7fff001feddb = t287;
    *(uint8_t*)0x7fff001fedda = t288;
    *(uint8_t*)0x7fff001fedd9 = t289;
    *(uint64_t*)0x7fff001fedd8 = v6272;

    // 0x1408ae620: and edx, edi
    *(bytes<0>*)<sym> = t290;

    // 0x1408ae640: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6354;

    // 0x1408ae64e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6381;

    // 0x1408ae67a: mov ebx, r10d
    *(bytes<0>*)<sym> = t291;

    // 0x1408ae67d: or ebx, r8d
    *(bytes<0>*)<sym> = t292;

    // 0x1408ae683: cmp rdi, rcx
    *(bytes<0>*)<sym> = t293;

    // 0x1408ae68c: cmp r14, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x1408ae696: cmp r9, rax
    *(bytes<0>*)<sym> = t295;

    // 0x1408ae699: adc edi, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x1408ae69b: add r10d, r8d
    *(bytes<0>*)<sym> = t297;

    // 0x1408ae69e: cmp r9, r14
    *(bytes<0>*)<sym> = t298;

    // 0x1408ae6a1: adc r10d, r11d
    *(bytes<0>*)<sym> = t299;

    // 0x1408ae6a4: sub r10d, edi
    *(bytes<0>*)<sym> = t300;

    // 0x1408ae718: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xec;
    *(uint8_t*)0x7fff001fee16 = 0x38;
    *(uint8_t*)0x7fff001fee15 = 0x5;
    *(uint8_t*)0x7fff001fee14 = 0x62;
    *(uint8_t*)0x7fff001fee13 = 0xac;
    *(uint8_t*)0x7fff001fee12 = 0x2c;
    *(uint8_t*)0x7fff001fee11 = 0xcf;
    *(uint64_t*)0x7fff001fee10 = v6704;

    // 0x1408ae723: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = 0xec;
    *(uint8_t*)0x7fff001fee46 = 0x38;
    *(uint8_t*)0x7fff001fee45 = 0x5;
    *(uint8_t*)0x7fff001fee44 = 0x62;
    *(uint8_t*)0x7fff001fee43 = 0xac;
    *(uint8_t*)0x7fff001fee42 = 0x2c;
    *(uint8_t*)0x7fff001fee41 = 0xcf;
    *(uint64_t*)0x7fff001fee40 = v6704;

    // 0x1408ae726: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6684;

    // 0x1408ae773: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
    *(uint64_t*)0x7fff001fee90 = v6808;

    // 0x1408ae7d5: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x9c;
    *(uint8_t*)0x7fff001fede6 = 0x7f;
    *(uint8_t*)0x7fff001fede5 = 0x2c;
    *(uint8_t*)0x7fff001fede4 = 0xac;
    *(uint8_t*)0x7fff001fede3 = 0x80;
    *(uint8_t*)0x7fff001fede2 = 0x5;
    *(uint8_t*)0x7fff001fede1 = 0x94;
    *(uint64_t*)0x7fff001fede0 = v6879;

    // 0x1408ae7fc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xab;
    *(uint8_t*)0x7fff001fedf6 = 0xae;
    *(uint8_t*)0x7fff001fedf5 = 0x93;
    *(uint8_t*)0x7fff001fedf4 = 0xa4;
    *(uint8_t*)0x7fff001fedf3 = 0x2b;
    *(uint8_t*)0x7fff001fedf2 = 0x79;
    *(uint8_t*)0x7fff001fedf1 = 0x55;
    *(uint64_t*)0x7fff001fedf0 = v6856;

    // 0x1408ae806: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6864;

    // 0x1408ae858: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xef;
    *(uint8_t*)0x7fff001fed9e = 0xd0;
    *(uint8_t*)0x7fff001fed9d = 0x5f;
    *(uint8_t*)0x7fff001fed9c = 0x1c;
    *(uint8_t*)0x7fff001fed9b = 0xc2;
    *(uint8_t*)0x7fff001fed9a = 0x4b;
    *(uint8_t*)0x7fff001fed99 = 0xe;
    *(uint64_t*)0x7fff001fed98 = v7036;

    // 0x1408ae874: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7069;

    // 0x1408ae887: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7094;

    // 0x1408ae892: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xab;
    *(uint8_t*)0x7fff001fedce = 0xae;
    *(uint8_t*)0x7fff001fedcd = 0x93;
    *(uint8_t*)0x7fff001fedcc = 0xa4;
    *(uint8_t*)0x7fff001fedcb = 0x2b;
    *(uint8_t*)0x7fff001fedca = 0x79;
    *(uint8_t*)0x7fff001fedc9 = 0x55;
    *(uint64_t*)0x7fff001fedc8 = v7111;

    // 0x1408ae8cb: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7180;

    // 0x1408ae8e3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7213;

    // 0x1408ae8fe: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7246;

    // 0x1408ae91b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7286;

    // 0x1408ae92e: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v7308;

    // 0x1408ae97a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x4b;
    *(uint8_t*)0x7fff001fef35 = 0x40;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0x2f;
    *(uint8_t*)0x7fff001fef32 = 0x32;
    *(uint8_t*)0x7fff001fef31 = 0x5f;
    *(uint64_t*)0x7fff001fef30 = v7404;

    // 0x1408ae99e: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v7441;

    // 0x1408ae9c0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
    *(uint64_t*)0x7fff001fefb0 = v7470;

    // 0x1408aea2f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0xfa;
    *(uint8_t*)0x7fff001fefdd = 0xf1;
    *(uint8_t*)0x7fff001fefdc = 0x87;
    *(uint8_t*)0x7fff001fefdb = 0x86;
    *(uint8_t*)0x7fff001fefda = 0x1d;
    *(uint8_t*)0x7fff001fefd9 = 0xa2;
    *(uint64_t*)0x7fff001fefd8 = v7596;

    // 0x1408aea76: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0xb;
    *(uint64_t*)0x7fff001fefe0 = v7699;

    // 0x1408aeabb: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t329;
    *(uint8_t*)0x7fff001fefee = t330;
    *(uint8_t*)0x7fff001fefed = t331;
    *(uint8_t*)0x7fff001fefec = t332;
    *(uint8_t*)0x7fff001fefeb = t333;
    *(uint8_t*)0x7fff001fefea = t334;
    *(uint8_t*)0x7fff001fefe9 = t335;
    *(uint64_t*)0x7fff001fefe8 = v7758;

    // 0x1408aeb09: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x40;
    *(uint8_t*)0x7fff001feff6 = 0x3a;
    *(uint8_t*)0x7fff001feff5 = 0xe1;
    *(uint8_t*)0x7fff001feff4 = 0x81;
    *(uint8_t*)0x7fff001feff3 = 0xb;
    *(uint8_t*)0x7fff001feff2 = 0xe4;
    *(uint8_t*)0x7fff001feff1 = 0xff;
    *(uint64_t*)0x7fff001feff0 = v7843;

    // 0x1403c9865: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1403c986a;

    // 0x1403c9872: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1403c9876;

    // 0xeb4b40642f3276b3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = 0x39;
```
