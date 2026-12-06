# Devirtualized pseudocode — chain driver_140471f5a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140471f5a` |
| seed | `0x48791126d4fa7747` |
| insns_emulated | `4000` |
| expected_insns | `922` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25d58` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 902 |
| raw mem_writes | 7136 |
| stmts after lifting | 8038 |
| constant-only writes before fold | 7272 |
| constant-only writes after fold  | 7272 |
| byte-stores coalesced | 6073 |
| stmts killed by DCE | 6591 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25d5a
```

## CSE common sub-expressions

```
    t1 = (v2897 - v2839)
    t2 = (v2899 - v3010)
    t3 = (v3025 + v3017)
    t4 = (v3010 + v2907)
    t5 = (v4622 ^ v4618)
    t6 = (v4624 * v4618)
    t7 = (v4635 >> 0x3c)
    t8 = (v4644 >> 0x20)
    t9 = (v4646 >> (zext<64>(extract<7:0>(v4637)) & 0x3f))
   t10 = (v4653 ^ v4631)
   t11 = (v4678 * v4618)
   t12 = (v4691 ^ v4689)
   t13 = (v4693 * v4689)
   t14 = (v4704 >> 0x3c)
   t15 = (v4713 >> 0x20)
   t16 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t17 = (v4722 ^ v4700)
   t18 = (v4729 * v4689)
   t19 = (v4685 ^ v4736)
   t20 = concat(0x0, ((v4800 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v4804)
   t22 = (v4816 ^ v4814)
   t23 = (v4818 * v4814)
   t24 = (v4829 >> 0x3c)
   t25 = (v4838 >> 0x20)
   t26 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
   t27 = (v4847 ^ v4825)
   t28 = (v4854 * v4814)
   t29 = (v4861 ^ v4736)
   t30 = concat(0x140003d, ((v4880 == 1) ? 0x1 : 0x0))
   t31 = (v4890 ^ v4888)
   t32 = (v4892 * v4888)
   t33 = (v4903 >> 0x3c)
   t34 = (v4912 >> 0x20)
   t35 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t36 = (v4921 ^ v4899)
   t37 = (v4928 * v4888)
   t38 = concat(extract<63:8>(v4939), (((v4800 == 1) ? 0x1 : 0x0) & ((v4880 == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v4939), 0x0)
   t40 = (v4935 ^ v4736)
   t41 = concat(0x0, ((v4977 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4981)
   t43 = (v4620 ^ v4991)
   t44 = (v4993 * v4991)
   t45 = (v5004 >> 0x3c)
   t46 = (v5013 >> 0x20)
   t47 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t48 = (v5022 ^ v5000)
   t49 = (v5029 * v4991)
   t50 = (v5036 ^ v4736)
   t51 = (v5063 + v5055)
   t52 = (v5119 ^ v5115)
   t53 = (v5121 * v5115)
   t54 = (v5132 >> 0x3c)
   t55 = (v5141 >> 0x20)
   t56 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
   t57 = (v5159 ^ v5157)
   t58 = (v5161 * v5157)
   t59 = (v5172 >> 0x3c)
   t60 = (v5181 >> 0x20)
   t61 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t62 = (v5150 ^ v5128)
   t63 = (v5197 * v5115)
   t64 = (v5190 ^ v5168)
   t65 = (v5208 * v5157)
   t66 = (v5215 ^ v5204)
   t67 = (v5268 ^ v5266)
   t68 = (v5270 * v5266)
   t69 = (v5281 >> 0x3c)
   t70 = (v5290 >> 0x20)
   t71 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
   t72 = (v5299 ^ v5277)
   t73 = (v5306 * v5266)
   t74 = (v5313 ^ v5204)
   t75 = concat(extract<63:8>(v5245), ((v5332 == 1) ? 0x1 : 0x0))
   t76 = (v5342 ^ v5340)
   t77 = (v5344 * v5340)
   t78 = (v5355 >> 0x3c)
   t79 = (v5364 >> 0x20)
   t80 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t81 = (v5373 ^ v5351)
   t82 = (v5393 * v5340)
   t83 = (v5400 ^ v5204)
   t84 = concat(extract<63:8>(v5404), ((v5419 == 1) ? 0x1 : 0x0))
   t85 = (v5117 ^ v5448)
   t86 = (v5450 * v5448)
   t87 = (v5461 >> 0x3c)
   t88 = (v5470 >> 0x20)
   t89 = (v5474 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
   t90 = (v5481 ^ v5472)
   t91 = (v5505 * v5448)
   t92 = (v5512 ^ v5204)
   t93 = (v5589 + v5539)
   t94 = concat(extract<63:8>(v5245), (((v5332 == 1) ? 0x1 : 0x0) & ((v5260 == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v5245), ((((v5332 == 1) ? 0x1 : 0x0) & ((v5260 == 1) ? 0x1 : 0x0)) & ((v5419 == 1) ? 0x1 : 0x0)))
   t96 = zext<?>(v5645)
   t97 = (v5965 - v5967)
   t98 = -(v5967)
   t99 = (v6371 - v6373)
  t100 = (v6523 - v6387)
  t101 = (v6533 + v6525)
  t102 = (v6736 - v6734)
  t103 = -(v6734)
  t104 = (v6519 - v6387)
  t105 = (v6843 + v6835)
  t106 = zext<?>(v6893)
  t107 = concat(extract<63:8>(v6894), 0x0)
  t108 = zext<?>(v6930)
  t109 = concat(0x0, ((v5419 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (((v5419 == 1) ? 0x1 : 0x0) & ((v5332 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, ((((v5419 == 1) ? 0x1 : 0x0) & ((v5332 == 1) ? 0x1 : 0x0)) & ((v5260 == 1) ? 0x1 : 0x0)))
  t112 = zext<?>(v6989)
  t113 = (v7529 * v7527)
  t114 = (v7535 >> 0x20)
  t115 = (v7544 >> 0x3c)
  t116 = (v7537 >> (zext<64>(extract<7:0>(v7546)) & 0x3f))
  t117 = (v7553 ^ v7531)
  t118 = (v7562 * v7527)
  t119 = (v7569 ^ v7523)
  t120 = (v7594 * v7573)
  t121 = -(v7596)
  t122 = (v7612 * v7573)
  t123 = (v7618 ^ v7523)
  t124 = (v7620 ^ v7614)
  t125 = (v7634 * v7573)
  t126 = (v7640 - v7636)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2054)
  t142 = extract<55:48>(v2054)
  t143 = extract<47:40>(v2054)
  t144 = extract<39:32>(v2054)
  t145 = extract<31:24>(v2054)
  t146 = extract<23:16>(v2054)
  t147 = extract<15:8>(v2054)
  t148 = extract<63:56>(v2058)
  t149 = extract<55:48>(v2058)
  t150 = extract<47:40>(v2058)
  t151 = extract<39:32>(v2058)
  t152 = extract<31:24>(v2058)
  t153 = extract<23:16>(v2058)
  t154 = extract<15:8>(v2058)
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2053)
  t170 = extract<55:48>(v2053)
  t171 = extract<47:40>(v2053)
  t172 = extract<39:32>(v2053)
  t173 = extract<31:24>(v2053)
  t174 = extract<23:16>(v2053)
  t175 = extract<15:8>(v2053)
  t176 = extract<63:56>(v2055)
  t177 = extract<55:48>(v2055)
  t178 = extract<47:40>(v2055)
  t179 = extract<39:32>(v2055)
  t180 = extract<31:24>(v2055)
  t181 = extract<23:16>(v2055)
  t182 = extract<15:8>(v2055)
  t183 = extract<63:56>(v2057)
  t184 = extract<55:48>(v2057)
  t185 = extract<47:40>(v2057)
  t186 = extract<39:32>(v2057)
  t187 = extract<31:24>(v2057)
  t188 = extract<23:16>(v2057)
  t189 = extract<15:8>(v2057)
  t190 = extract<63:56>(v2403)
  t191 = extract<55:48>(v2403)
  t192 = extract<47:40>(v2403)
  t193 = extract<39:32>(v2403)
  t194 = extract<31:24>(v2403)
  t195 = extract<23:16>(v2403)
  t196 = extract<15:8>(v2403)
  t197 = extract<63:56>(v2059)
  t198 = extract<55:48>(v2059)
  t199 = extract<47:40>(v2059)
  t200 = extract<39:32>(v2059)
  t201 = extract<31:24>(v2059)
  t202 = extract<23:16>(v2059)
  t203 = extract<15:8>(v2059)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v2839)
  t212 = extract<55:48>(v2839)
  t213 = extract<47:40>(v2839)
  t214 = extract<39:32>(v2839)
  t215 = extract<31:24>(v2839)
  t216 = extract<23:16>(v2839)
  t217 = extract<15:8>(v2839)
  t218 = extract<63:56>(v3415)
  t219 = extract<55:48>(v3415)
  t220 = extract<47:40>(v3415)
  t221 = extract<39:32>(v3415)
  t222 = extract<31:24>(v3415)
  t223 = extract<23:16>(v3415)
  t224 = extract<15:8>(v3415)
  t225 = extract<63:56>(v3428)
  t226 = extract<55:48>(v3428)
  t227 = extract<47:40>(v3428)
  t228 = extract<39:32>(v3428)
  t229 = extract<31:24>(v3428)
  t230 = extract<23:16>(v3428)
  t231 = extract<15:8>(v3428)
  t232 = extract<63:56>(v3441)
  t233 = extract<55:48>(v3441)
  t234 = extract<47:40>(v3441)
  t235 = extract<39:32>(v3441)
  t236 = extract<31:24>(v3441)
  t237 = extract<23:16>(v3441)
  t238 = extract<15:8>(v3441)
  t239 = extract<63:56>(v3467)
  t240 = extract<55:48>(v3467)
  t241 = extract<47:40>(v3467)
  t242 = extract<39:32>(v3467)
  t243 = extract<31:24>(v3467)
  t244 = extract<23:16>(v3467)
  t245 = extract<15:8>(v3467)
  t246 = extract<63:56>(v3480)
  t247 = extract<55:48>(v3480)
  t248 = extract<47:40>(v3480)
  t249 = extract<39:32>(v3480)
  t250 = extract<31:24>(v3480)
  t251 = extract<23:16>(v3480)
  t252 = extract<15:8>(v3480)
  t253 = extract<63:56>(v3493)
  t254 = extract<55:48>(v3493)
  t255 = extract<47:40>(v3493)
  t256 = extract<39:32>(v3493)
  t257 = extract<31:24>(v3493)
  t258 = extract<23:16>(v3493)
  t259 = extract<15:8>(v3493)
  t260 = extract<63:56>(v3532)
  t261 = extract<55:48>(v3532)
  t262 = extract<47:40>(v3532)
  t263 = extract<39:32>(v3532)
  t264 = extract<31:24>(v3532)
  t265 = extract<23:16>(v3532)
  t266 = extract<15:8>(v3532)
  t267 = (v4778 - v4785)
  t268 = extract<31:0>(v4802)
  t269 = ((v4800 == 1) ? 0x1 : 0x0)
  t270 = (v4865 - v4872)
  t271 = ((v4880 == 1) ? 0x1 : 0x0)
  t272 = (v4955 - v4962)
  t273 = extract<31:0>(v4979)
  t274 = ((v4977 == 1) ? 0x1 : 0x0)
  t275 = (v5245 - v5252)
  t276 = (v5317 - v5324)
  t277 = ((v5332 == 1) ? 0x1 : 0x0)
  t278 = (v5404 - v5411)
  t279 = ((((v5332 == 1) ? 0x1 : 0x0) & ((v5260 == 1) ? 0x1 : 0x0)) & ((v5419 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v5644)
  t281 = extract<63:56>(v6041)
  t282 = extract<55:48>(v6041)
  t283 = extract<47:40>(v6041)
  t284 = extract<39:32>(v6041)
  t285 = extract<31:24>(v6041)
  t286 = extract<23:16>(v6041)
  t287 = extract<15:8>(v6041)
  t288 = extract<63:56>(v6800)
  t289 = extract<55:48>(v6800)
  t290 = extract<47:40>(v6800)
  t291 = extract<39:32>(v6800)
  t292 = extract<31:24>(v6800)
  t293 = extract<23:16>(v6800)
  t294 = extract<15:8>(v6800)
  t295 = ((((v5419 == 1) ? 0x1 : 0x0) & ((v5332 == 1) ? 0x1 : 0x0)) & ((v5260 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v6988)
  t297 = extract<63:56>(v6857)
  t298 = extract<55:48>(v6857)
  t299 = extract<47:40>(v6857)
  t300 = extract<39:32>(v6857)
  t301 = extract<31:24>(v6857)
  t302 = extract<23:16>(v6857)
  t303 = extract<15:8>(v6857)
  t304 = extract<63:56>(v7401)
  t305 = extract<55:48>(v7401)
  t306 = extract<47:40>(v7401)
  t307 = extract<39:32>(v7401)
  t308 = extract<31:24>(v7401)
  t309 = extract<23:16>(v7401)
  t310 = extract<15:8>(v7401)
  t311 = extract<63:56>(v7409)
  t312 = extract<55:48>(v7409)
  t313 = extract<47:40>(v7409)
  t314 = extract<39:32>(v7409)
  t315 = extract<31:24>(v7409)
  t316 = extract<23:16>(v7409)
  t317 = extract<15:8>(v7409)
  t318 = extract<63:56>(v7441)
  t319 = extract<55:48>(v7441)
  t320 = extract<47:40>(v7441)
  t321 = extract<39:32>(v7441)
  t322 = extract<31:24>(v7441)
  t323 = extract<23:16>(v7441)
  t324 = extract<15:8>(v7441)
  t325 = extract<63:56>(v7439)
  t326 = extract<55:48>(v7439)
  t327 = extract<47:40>(v7439)
  t328 = extract<39:32>(v7439)
  t329 = extract<31:24>(v7439)
  t330 = extract<23:16>(v7439)
  t331 = extract<15:8>(v7439)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b6d688: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c35696: mov rbp, rsp
    rbp = v2783;

    // 0x140c356a0: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140c356a8: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x140c356cf: mov rsi, rcx
    rsi = v2835;

    // 0x140c356d2: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140c356e1: mov rcx, rax
    rcx = v2841;

    // 0x140c356e4: mov r8, rax
    r8 = v2841;

    // 0x140c356ea: mov rax, rcx
    rax = v2847;

    // 0x140c356ed: mov r9, rcx
    r9 = v2847;

    // 0x140c35707: add rdi, rcx
    rdi = v2881;

    // 0x140c3570a: mov rax, r8
    rax = v2845;

    // 0x140c3570d: sub rax, rdx
    rax = t1;

    // 0x140c35710: mov r8, rdx
    r8 = v2839;

    // 0x140c3571a: mov rcx, rsi
    rcx = v2837;

    // 0x140c35732: mov rcx, r9
    rcx = v2857;

    // 0x140c35757: add r15, rdx
    r15 = v2981;

    // 0x140c35767: sub rax, r11
    rax = t2;

    // 0x140c35774: add rcx, rax
    rcx = t3;

    // 0x140c35777: mov rdx, rsi
    rdx = v2837;

    // 0x140c35785: add r11, r8
    r11 = t4;

    // 0x140c35788: add r11, rcx
    r11 = v3052;

    // 0x140c35798: mov rax, r9
    rax = v2857;

    // 0x140c357ea: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140c357fc: mov rax, r9
    rax = v3180;

    // 0x140c357ff: xor rax, r13
    rax = v3182;

    // 0x140c35806: mov rcx, rax
    rcx = v3193;

    // 0x140c3580d: mov r14, rax
    r14 = v3193;

    // 0x140c35839: mov rdx, r9
    rdx = v3180;

    // 0x140c3583c: xor rdx, rax
    rdx = v3254;

    // 0x140c35843: mov rcx, rdx
    rcx = v3265;

    // 0x140c3584a: mov r13, rdx
    r13 = v3265;

    // 0x140c35883: mov rdx, r9
    rdx = v3180;

    // 0x140c3588a: xor rdx, r14
    rdx = v3340;

    // 0x140c35891: mov rcx, rdx
    rcx = v3362;

    // 0x140c35898: mov rax, rdx
    rax = v3362;

    // 0x140c358a9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c358b4: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c358bd: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140c358c9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140c358d5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140c358e4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140c358f3: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c35902: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140c3592f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c3593e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140c35963: mov r14, qword ptr [rbp - 0x10]
    r14 = v3239;

    // 0x140c35979: mov rax, qword ptr [rbp - 0xc8]
    rax = v2839;

    // 0x140c35980: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2922;

    // 0x140c359ad: mov rdi, r9
    rdi = v3180;

    // 0x140c359b0: xor rdi, rdx
    rdi = v3637;

    // 0x140c359b7: mov rcx, rdi
    rcx = v3648;

    // 0x140c359be: mov r9, rdi
    r9 = v3648;

    // 0x140c35a00: mov rax, qword ptr [rbp - 0xc0]
    rax = v3133;

    // 0x140c35a0a: sub rax, rbx
    rax = v3743;

    // 0x140c35a1c: imul r8, rdx
    r8 = v3224;

    // 0x140c35a20: mov rdi, rdx
    rdi = v3769;

    // 0x140c35a2a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2805;

    // 0x140c35a34: add rsi, rbx
    rsi = v3803;

    // 0x140c35a37: mov r15, qword ptr [rbp - 0x40]
    r15 = v3118;

    // 0x140c35a3f: add rsi, rcx
    rsi = v3811;

    // 0x140c35a5d: mov r14, qword ptr [rbp - 0x28]
    r14 = v2857;

    // 0x140c35a61: mov rax, r14
    rax = v3846;

    // 0x140c35a74: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2837;

    // 0x140c35a82: add rsi, rcx
    rsi = v3874;

    // 0x140c35a96: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3454;

    // 0x140c35aa7: mov rax, rcx
    rax = v3914;

    // 0x140c35aaa: mov rbx, rcx
    rbx = v3914;

    // 0x140c35abd: mov rdx, r11
    rdx = v3868;

    // 0x140c35ac7: add rsi, rcx
    rsi = v3950;

    // 0x140c35aef: mov rsi, rdx
    rsi = v3944;

    // 0x140c35af5: add r11, rax
    r11 = v4010;

    // 0x140c35b05: mov rcx, r14
    rcx = v3846;

    // 0x140c35b25: mov r14, qword ptr [rbp - 0x30]
    r14 = v3153;

    // 0x140c35b3d: mov r14, rsi
    r14 = v4008;

    // 0x140c35b43: sub rcx, rax
    rcx = v4090;

    // 0x140c35b53: imul rdx, rdi
    rdx = v4076;

    // 0x140c35b5d: add rbx, rax
    rbx = v4128;

    // 0x140c35b60: mov rdi, r15
    rdi = v3819;

    // 0x140c35b67: add rbx, rsi
    rbx = v4136;

    // 0x140c35b88: mov r15, r10
    r15 = v2807;

    // 0x140c35baf: add rcx, rdx
    rcx = v4217;

    // 0x140c35bc0: mov rsi, r9
    rsi = v3835;

    // 0x140c35bc3: xor rsi, rdx
    rsi = v4248;

    // 0x140c35bca: mov rcx, rsi
    rcx = v4259;

    // 0x140c35bd1: mov r10, rsi
    r10 = v4259;

    // 0x140c35be5: mov rbx, r9
    rbx = v3835;

    // 0x140c35be8: xor r9, r8
    r9 = v4288;

    // 0x140c35bef: mov rcx, r9
    rcx = v4299;

    // 0x140c35bf6: mov rax, r9
    rax = v4299;

    // 0x140c35c18: mov r8, rbx
    r8 = v4290;

    // 0x140c35c1b: xor r8, rsi
    r8 = v4350;

    // 0x140c35c22: mov rcx, r8
    rcx = v4361;

    // 0x140c35c29: mov rdx, r8
    rdx = v4361;

    // 0x140c35c47: mov r8, rbx
    r8 = v4290;

    // 0x140c35c4e: xor r8, rsi
    r8 = v4408;

    // 0x140c35c55: mov rcx, r8
    rcx = v4430;

    // 0x140c35c5c: mov r9, r8
    r9 = v4430;

    // 0x140c35cb4: mov r9, rbx
    r9 = v4290;

    // 0x140c35cb7: xor r9, r8
    r9 = v4539;

    // 0x140c35cbe: mov rcx, r9
    rcx = v4550;

    // 0x140c35cc5: mov rbx, r9
    rbx = v4550;

    // 0x140c35ceb: mov rbx, rcx
    rbx = v4614;

    // 0x140c35cf8: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3493;

    // 0x140c35cff: mov r8, rdi
    r8 = v4620;

    // 0x140c35d02: xor r8, rax
    r8 = t5;

    // 0x140c35d05: imul r8, rax
    r8 = t6;

    // 0x140c35d09: mov rcx, r8
    rcx = v4631;

    // 0x140c35d0c: shr rcx, 0x3c
    rcx = t7;

    // 0x140c35d10: mov r9, r8
    r9 = v4631;

    // 0x140c35d13: shr r9, 0x20
    r9 = t8;

    // 0x140c35d17: shr r9, cl
    r9 = t9;

    // 0x140c35d23: xor r9, r8
    r9 = t10;

    // 0x140c35d26: imul r9, rax
    r9 = t11;

    // 0x140c35d34: mov r8, rdi
    r8 = v4620;

    // 0x140c35d37: xor r8, rax
    r8 = t12;

    // 0x140c35d3a: imul r8, rax
    r8 = t13;

    // 0x140c35d3e: mov rcx, r8
    rcx = v4700;

    // 0x140c35d41: shr rcx, 0x3c
    rcx = t14;

    // 0x140c35d45: mov rsi, r8
    rsi = v4700;

    // 0x140c35d48: shr rsi, 0x20
    rsi = t15;

    // 0x140c35d4c: shr rsi, cl
    rsi = t16;

    // 0x140c35d4f: xor rsi, r8
    rsi = t17;

    // 0x140c35d52: imul rsi, rax
    rsi = t18;

    // 0x140c35d5a: mov r10, r15
    r10 = v4187;

    // 0x140c35d6e: sub rax, rdx
    rax = v4764;

    // 0x140c35d75: xor r9, rsi
    r9 = t19;

    // 0x140c35d87: sete bl
    rbx = t20;

    // 0x140c35d8a: mov r12d, ebx
    r12 = t21;

    // 0x140c35d9a: mov r9, rdi
    r9 = v4620;

    // 0x140c35d9d: xor r9, r8
    r9 = t22;

    // 0x140c35da0: imul r9, r8
    r9 = t23;

    // 0x140c35da4: mov rcx, r9
    rcx = v4825;

    // 0x140c35da7: shr rcx, 0x3c
    rcx = t24;

    // 0x140c35dab: mov rbx, r9
    rbx = v4825;

    // 0x140c35dae: shr rbx, 0x20
    rbx = t25;

    // 0x140c35db2: shr rbx, cl
    rbx = t26;

    // 0x140c35db5: xor rbx, r9
    rbx = t27;

    // 0x140c35db8: imul rbx, r8
    rbx = t28;

    // 0x140c35dbc: xor rbx, rsi
    rbx = t29;

    // 0x140c35dcc: sete r13b
    r13 = t30;

    // 0x140c35dde: mov r9, rdi
    r9 = v4620;

    // 0x140c35de1: xor r9, r8
    r9 = t31;

    // 0x140c35de4: imul r9, r8
    r9 = t32;

    // 0x140c35de8: mov rcx, r9
    rcx = v4899;

    // 0x140c35deb: shr rcx, 0x3c
    rcx = t33;

    // 0x140c35def: mov rbx, r9
    rbx = v4899;

    // 0x140c35df2: shr rbx, 0x20
    rbx = t34;

    // 0x140c35df6: shr rbx, cl
    rbx = t35;

    // 0x140c35df9: xor rbx, r9
    rbx = t36;

    // 0x140c35dfc: imul rbx, r8
    rbx = t37;

    // 0x140c35e00: mov r9d, r12d
    r9 = t21;

    // 0x140c35e03: and r9b, r13b
    r9 = t38;

    // 0x140c35e06: and r9b, r14b
    r9 = t39;

    // 0x140c35e09: xor rbx, rsi
    rbx = t40;

    // 0x140c35e1c: sete r8b
    r8 = t41;

    // 0x140c35e20: mov r12d, r8d
    r12 = t42;

    // 0x140c35e31: xor rdi, r8
    rdi = t43;

    // 0x140c35e34: imul rdi, r8
    rdi = t44;

    // 0x140c35e38: mov rcx, rdi
    rcx = v5000;

    // 0x140c35e3b: shr rcx, 0x3c
    rcx = t45;

    // 0x140c35e3f: mov r14, rdi
    r14 = v5000;

    // 0x140c35e42: shr r14, 0x20
    r14 = t46;

    // 0x140c35e46: shr r14, cl
    r14 = t47;

    // 0x140c35e49: xor r14, rdi
    r14 = t48;

    // 0x140c35e4c: imul r14, r8
    r14 = t49;

    // 0x140c35e50: xor r14, rsi
    r14 = t50;

    // 0x140c35e53: add rax, rdx
    rax = v4740;

    // 0x140c35e56: sub r14, rax
    r14 = v5040;

    // 0x140c35e63: add rdx, r14
    rdx = t51;

    // 0x140c35e7f: sub rsi, rax
    rsi = v5097;

    // 0x140c35e82: sub rsi, rdx
    rsi = v5099;

    // 0x140c35e8f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3441;

    // 0x140c35e93: mov r8, rdi
    r8 = v5117;

    // 0x140c35e96: xor r8, r14
    r8 = t52;

    // 0x140c35e99: imul r8, r14
    r8 = t53;

    // 0x140c35e9d: mov rcx, r8
    rcx = v5128;

    // 0x140c35ea0: shr rcx, 0x3c
    rcx = t54;

    // 0x140c35ea4: mov r9, r8
    r9 = v5128;

    // 0x140c35ea7: shr r9, 0x20
    r9 = t55;

    // 0x140c35eab: shr r9, cl
    r9 = t56;

    // 0x140c35eb8: mov r13, rdi
    r13 = v5117;

    // 0x140c35ebb: xor r13, rbx
    r13 = t57;

    // 0x140c35ebe: imul r13, rbx
    r13 = t58;

    // 0x140c35ec2: mov rcx, r13
    rcx = v5168;

    // 0x140c35ec5: shr rcx, 0x3c
    rcx = t59;

    // 0x140c35ec9: mov r12, r13
    r12 = v5168;

    // 0x140c35ecc: shr r12, 0x20
    r12 = t60;

    // 0x140c35ed0: shr r12, cl
    r12 = t61;

    // 0x140c35ed3: xor r9, r8
    r9 = t62;

    // 0x140c35ed6: imul r9, r14
    r9 = t63;

    // 0x140c35eda: xor r12, r13
    r12 = t64;

    // 0x140c35edd: imul r12, rbx
    r12 = t65;

    // 0x140c35ef5: xor r12, r9
    r12 = t66;

    // 0x140c35f13: mov rbx, rdi
    rbx = v5117;

    // 0x140c35f16: xor rbx, r8
    rbx = t67;

    // 0x140c35f19: imul rbx, r8
    rbx = t68;

    // 0x140c35f1d: mov rcx, rbx
    rcx = v5277;

    // 0x140c35f20: shr rcx, 0x3c
    rcx = t69;

    // 0x140c35f24: mov r14, rbx
    r14 = v5277;

    // 0x140c35f27: shr r14, 0x20
    r14 = t70;

    // 0x140c35f2b: shr r14, cl
    r14 = t71;

    // 0x140c35f2e: xor r14, rbx
    r14 = t72;

    // 0x140c35f31: imul r14, r8
    r14 = t73;

    // 0x140c35f35: xor r14, r9
    r14 = t74;

    // 0x140c35f45: sete r12b
    r12 = t75;

    // 0x140c35f57: mov rbx, rdi
    rbx = v5117;

    // 0x140c35f5a: xor rbx, r8
    rbx = t76;

    // 0x140c35f5d: imul rbx, r8
    rbx = t77;

    // 0x140c35f61: mov rcx, rbx
    rcx = v5351;

    // 0x140c35f64: shr rcx, 0x3c
    rcx = t78;

    // 0x140c35f68: mov r14, rbx
    r14 = v5351;

    // 0x140c35f6b: shr r14, 0x20
    r14 = t79;

    // 0x140c35f6f: shr r14, cl
    r14 = t80;

    // 0x140c35f7c: mov r10, qword ptr [rbp - 0x68]
    r10 = v3882;

    // 0x140c35f80: mov r13, qword ptr [rbp - 0x70]
    r13 = v4290;

    // 0x140c35f88: xor r14, rbx
    r14 = t81;

    // 0x140c35f8b: imul r14, r8
    r14 = t82;

    // 0x140c35f8f: xor r14, r9
    r14 = t83;

    // 0x140c35fa9: mov r8, qword ptr [rbp - 0x58]
    r8 = v3958;

    // 0x140c35fc3: sete r14b
    r14 = t84;

    // 0x140c35fd5: xor rdi, r8
    rdi = t85;

    // 0x140c35fd8: imul rdi, r8
    rdi = t86;

    // 0x140c35fdc: mov rcx, rdi
    rcx = v5457;

    // 0x140c35fdf: shr rcx, 0x3c
    rcx = t87;

    // 0x140c35fe3: mov r11, rdi
    r11 = v5457;

    // 0x140c35fe6: mov rbx, rdi
    rbx = v5457;

    // 0x140c35fe9: shr r11, 0x20
    r11 = t88;

    // 0x140c35fed: shr r11, cl
    r11 = t89;

    // 0x140c35ffa: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4150;

    // 0x140c35ffe: mov r13, qword ptr [rbp - 0x48]
    r13 = v4229;

    // 0x140c36006: xor r11, rbx
    r11 = t90;

    // 0x140c36009: imul r11, r8
    r11 = t91;

    // 0x140c3600d: xor r11, r9
    r11 = t92;

    // 0x140c36010: sub r11, rax
    r11 = v5516;

    // 0x140c36013: sub r11, rdx
    r11 = v5523;

    // 0x140c36016: sub r11, rsi
    r11 = v5531;

    // 0x140c36023: mov r9, qword ptr [rbp - 0x38]
    r9 = v3180;

    // 0x140c36027: mov r8, r9
    r8 = v5549;

    // 0x140c3602a: xor r8, rdi
    r8 = v5547;

    // 0x140c36031: mov rcx, r8
    rcx = v5560;

    // 0x140c36038: mov rbx, r8
    rbx = v5560;

    // 0x140c3604c: add rcx, r11
    rcx = t93;

    // 0x140c3605a: mov r8, rbx
    r8 = v5610;

    // 0x140c36061: and r12b, byte ptr [rbp - 0x28]
    r12 = t94;

    // 0x140c36065: and r12b, r14b
    r12 = t95;

    // 0x140c36068: movzx edi, r12b
    rdi = t96;

    // 0x140c3606c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3118;

    // 0x140c36076: mov r11, rdi
    r11 = v5650;

    // 0x140c3607d: sub r8, rax
    r8 = v5617;

    // 0x140c36080: sub r8, rdx
    r8 = v5674;

    // 0x140c36083: sub r8, rsi
    r8 = v5682;

    // 0x140c36086: sub r8, rcx
    r8 = v5690;

    // 0x140c36096: add rax, qword ptr [rbp - 0xd0]
    rax = v3402;

    // 0x140c3609d: add rax, rdx
    rax = v5716;

    // 0x140c360a0: add rax, rsi
    rax = v5724;

    // 0x140c360a3: add rax, rcx
    rax = v5732;

    // 0x140c360b3: mov rsi, rcx
    rsi = v5750;

    // 0x140c360b6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3769;

    // 0x140c360bc: mov rax, qword ptr [rbp - 0x78]
    rax = v4187;

    // 0x140c360c8: mov rax, r10
    rax = v5425;

    // 0x140c360d2: mov r8, rdx
    r8 = v5762;

    // 0x140c360d9: add rsi, rdi
    rsi = v5758;

    // 0x140c360e0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3415;

    // 0x140c360e4: sub rdx, rax
    rdx = v5833;

    // 0x140c360e7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5075;

    // 0x140c360eb: or rdi, r15
    rdi = v4757;

    // 0x140c360ee: mov rcx, rdx
    rcx = v5835;

    // 0x140c360f1: mov rsi, rdx
    rsi = v5835;

    // 0x140c360fc: mov rdx, r9
    rdx = v5549;

    // 0x140c360ff: sub rdx, rax
    rdx = v5871;

    // 0x140c36102: add rax, rcx
    rax = v5856;

    // 0x140c36105: sub rdx, rcx
    rdx = v5873;

    // 0x140c36108: sub rsi, rcx
    rsi = v5854;

    // 0x140c3610b: mov r14, qword ptr [rbp - 0x98]
    r14 = v5228;

    // 0x140c36116: add rax, rdx
    rax = v5907;

    // 0x140c36119: mov r9, rsi
    r9 = v5897;

    // 0x140c3611c: sub r9, rdx
    r9 = v5919;

    // 0x140c3611f: mov rcx, r8
    rcx = v5801;

    // 0x140c36122: or rcx, r11
    rcx = v5661;

    // 0x140c36129: mov rsi, rcx
    rsi = v5931;

    // 0x140c36130: add r9, rax
    r9 = v5911;

    // 0x140c36133: mov r11, r9
    r11 = v5955;

    // 0x140c36136: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3428;

    // 0x140c3613d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3480;

    // 0x140c36144: sub r9, rdx
    r9 = t97;

    // 0x140c36147: mov rax, rdi
    rax = v5845;

    // 0x140c3614e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4290;

    // 0x140c36152: sub rcx, rdx
    rcx = t98;

    // 0x140c36155: add rdx, rax
    rdx = v5967;

    // 0x140c36158: sub rcx, rax
    rcx = v5985;

    // 0x140c3615b: sub r9, rax
    r9 = v5969;

    // 0x140c36162: add rdx, rcx
    rdx = v5993;

    // 0x140c36165: sub r9, rcx
    r9 = v6009;

    // 0x140c3616c: add r9, rdx
    r9 = v6021;

    // 0x140c36179: mov rbx, r10
    rbx = v5425;

    // 0x140c361ae: or rcx, rdi
    rcx = v6126;

    // 0x140c361e1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x140c361e8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5814;

    // 0x140c3621d: or rsi, rdx
    rsi = v6338;

    // 0x140c3623b: mov r10, r11
    r10 = v6363;

    // 0x140c3623e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3493;

    // 0x140c36245: sub r10, rax
    r10 = t99;

    // 0x140c3624c: add r10, rax
    r10 = v6373;

    // 0x140c36259: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3180;

    // 0x140c3625d: mov r8, rdx
    r8 = v6397;

    // 0x140c36260: xor r8, rdi
    r8 = v6395;

    // 0x140c36267: mov rcx, r8
    rcx = v6408;

    // 0x140c3626e: mov rax, r8
    rax = v6408;

    // 0x140c3627f: mov r13, rdx
    r13 = v6397;

    // 0x140c36282: mov rbx, rdx
    rbx = v6397;

    // 0x140c3628f: xor rdx, rdi
    rdx = v6452;

    // 0x140c36296: mov rcx, rdx
    rcx = v6461;

    // 0x140c3629d: mov r8, rdx
    r8 = v6461;

    // 0x140c362cc: mov rdi, rcx
    rdi = v6510;

    // 0x140c362cf: sub rdi, r10
    rdi = t100;

    // 0x140c362dc: add rcx, rdi
    rcx = t101;

    // 0x140c362df: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5650;

    // 0x140c362e7: or rdx, r14
    rdx = v5905;

    // 0x140c362ee: mov r9, qword ptr [rbp - 0x18]
    r9 = v5762;

    // 0x140c362f2: or r15, r9
    r15 = v6567;

    // 0x140c362f5: or r15, rdx
    r15 = v6549;

    // 0x140c362f8: or r15, qword ptr [rbp - 0x30]
    r15 = v5075;

    // 0x140c362fc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3467;

    // 0x140c36303: sub rdx, rsi
    rdx = v6590;

    // 0x140c3630a: add r15, rsi
    r15 = v6345;

    // 0x140c36315: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3133;

    // 0x140c36323: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4290;

    // 0x140c36327: sub r13, rdx
    r13 = v6448;

    // 0x140c3632a: mov r15, qword ptr [rbp - 0x20]
    r15 = v5845;

    // 0x140c3632e: mov rsi, r15
    rsi = v6643;

    // 0x140c36335: sub rdi, rdx
    rdi = v6625;

    // 0x140c36338: sub rdi, rsi
    rdi = v6651;

    // 0x140c3633b: mov r8, rdi
    r8 = v6659;

    // 0x140c3634f: sub r13, rsi
    r13 = v6635;

    // 0x140c36356: add r8, rdi
    r8 = v6689;

    // 0x140c36359: sub r13, rdi
    r13 = v6681;

    // 0x140c3635c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5931;

    // 0x140c36364: add r13, r8
    r13 = v6693;

    // 0x140c3636f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2839;

    // 0x140c36376: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3545;

    // 0x140c3637d: sub rdx, rsi
    rdx = t102;

    // 0x140c36384: sub rbx, rsi
    rbx = t103;

    // 0x140c36387: sub rbx, rdx
    rbx = v6750;

    // 0x140c3638e: add rbx, rdx
    rbx = v6746;

    // 0x140c36391: add rsi, rbx
    rsi = v6734;

    // 0x140c3639b: mov r14, rdi
    r14 = v6709;

    // 0x140c3639e: add rbx, rsi
    rbx = v6778;

    // 0x140c363a9: sub rax, r10
    rax = t104;

    // 0x140c363ac: add r10, rcx
    r10 = v6387;

    // 0x140c363af: sub rax, rcx
    rax = v6819;

    // 0x140c363bc: add rcx, rax
    rcx = t105;

    // 0x140c363c3: add rcx, r10
    rcx = v6827;

    // 0x140c363d0: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3519;

    // 0x140c363d7: sub rdi, r8
    rdi = v6869;

    // 0x140c363df: mov r15, qword ptr [rbp - 0x118]
    r15 = v3506;

    // 0x140c363e6: sbb r15, rbx
    r15 = v6881;

    // 0x140c363e9: mov rax, qword ptr [rbp - 0xa8]
    rax = v2837;

    // 0x140c363f0: mov edx, dword ptr [rbp - 0x7c]
    rdx = t106;

    // 0x140c363f3: and dl, al
    rdx = t107;

    // 0x140c363f5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3118;

    // 0x140c36402: and dl, byte ptr [rbp - 2]
    rdx = t107;

    // 0x140c36408: mov r10d, dword ptr [rbp - 0x80]
    r10 = t108;

    // 0x140c3642b: mov al, byte ptr [rbp - 0x58]
    rax = t109;

    // 0x140c3642e: and al, byte ptr [rbp - 1]
    rax = t110;

    // 0x140c36431: and al, byte ptr [rbp - 0x28]
    rax = t111;

    // 0x140c36434: movzx eax, al
    rax = t112;

    // 0x140c3643f: mov rsi, r15
    rsi = v6883;

    // 0x140c36449: add rdx, rsi
    rdx = v7015;

    // 0x140c3644c: add rax, r8
    rax = v6867;

    // 0x140c3646a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3532;

    // 0x140c36471: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5429;

    // 0x140c36475: sub rdx, rcx
    rdx = v7081;

    // 0x140c36478: mov rax, rdx
    rax = v7085;

    // 0x140c3647b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5845;

    // 0x140c36483: sub r11, rcx
    r11 = v6363;

    // 0x140c36486: sub r11, rax
    r11 = v7101;

    // 0x140c36491: add rcx, rax
    rcx = v7097;

    // 0x140c36494: sub rdx, rax
    rdx = v7085;

    // 0x140c36497: add rcx, r11
    rcx = v7117;

    // 0x140c3649a: sub rdx, r11
    rdx = v7129;

    // 0x140c364a1: add rdx, rcx
    rdx = v7137;

    // 0x140c364ac: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4495;

    // 0x140c364b3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5610;

    // 0x140c364ce: mov rdx, rcx
    rdx = v7198;

    // 0x140c364e2: add rcx, rax
    rcx = v7210;

    // 0x140c364f7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4660;

    // 0x140c3651a: add rdx, rcx
    rdx = v7255;

    // 0x140c36521: sub rcx, rdx
    rcx = v7251;

    // 0x140c3652e: add rsi, rcx
    rsi = v7277;

    // 0x140c36536: sub rcx, rsi
    rcx = v7269;

    // 0x140c36543: add rdi, rcx
    rdi = v7299;

    // 0x140c3654a: add rax, qword ptr [rbp - 0xb8]
    rax = v3454;

    // 0x140c36551: add rax, rdx
    rax = v7313;

    // 0x140c36554: add rax, rsi
    rax = v7321;

    // 0x140c36557: add rax, rdi
    rax = v7329;

    // 0x140c36572: pop rbp
    rbp = v2057;

    // 0x1403d4736: mov rsp, r12
    rsp = v6249;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5963;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6041;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v6604;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6715;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6800;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6857;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7157;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7395;

    // 0x14014ff7b: mov rax, rcx
    rax = v7389;

    // 0x14014ff88: mov r10, rsi
    r10 = v7523;

    // 0x14014ff8b: imul r10, r8
    r10 = t113;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7531;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t114;

    // 0x14014ff96: mov rcx, r10
    rcx = v7531;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t115;

    // 0x14014ff9d: shr rbx, cl
    rbx = t116;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7445;

    // 0x14014ffa3: xor rbx, r10
    rbx = t117;

    // 0x14014ffa6: imul rbx, r8
    rbx = t118;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t119;

    // 0x14014ffb1: or rax, r9
    rax = v7419;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t120;

    // 0x14014ffc9: neg rcx
    rcx = t121;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t122;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t123;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t124;

    // 0x14014fff8: imul rdx, rbx
    rdx = t125;

    // 0x140150003: sub r9, rdx
    r9 = t126;

    // 0x140150006: mov rdx, rax
    rdx = v7587;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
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
    *(uint8_t*)0x7fff001fee77 = t134;
    *(uint8_t*)0x7fff001fee76 = t135;
    *(uint8_t*)0x7fff001fee75 = t136;
    *(uint8_t*)0x7fff001fee74 = t137;
    *(uint8_t*)0x7fff001fee73 = t138;
    *(uint8_t*)0x7fff001fee72 = t139;
    *(uint8_t*)0x7fff001fee71 = t140;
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
    *(uint8_t*)0x7fff001fee97 = t141;
    *(uint8_t*)0x7fff001fee96 = t142;
    *(uint8_t*)0x7fff001fee95 = t143;
    *(uint8_t*)0x7fff001fee94 = t144;
    *(uint8_t*)0x7fff001fee93 = t145;
    *(uint8_t*)0x7fff001fee92 = t146;
    *(uint8_t*)0x7fff001fee91 = t147;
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
    *(uint8_t*)0x7fff001feecf = t148;
    *(uint8_t*)0x7fff001feece = t149;
    *(uint8_t*)0x7fff001feecd = t150;
    *(uint8_t*)0x7fff001feecc = t151;
    *(uint8_t*)0x7fff001feecb = t152;
    *(uint8_t*)0x7fff001feeca = t153;
    *(uint8_t*)0x7fff001feec9 = t154;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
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
    *(uint8_t*)0x7fff001fef2f = t162;
    *(uint8_t*)0x7fff001fef2e = t163;
    *(uint8_t*)0x7fff001fef2d = t164;
    *(uint8_t*)0x7fff001fef2c = t165;
    *(uint8_t*)0x7fff001fef2b = t166;
    *(uint8_t*)0x7fff001fef2a = t167;
    *(uint8_t*)0x7fff001fef29 = t168;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t169;
    *(uint8_t*)0x7fff001fef3e = t170;
    *(uint8_t*)0x7fff001fef3d = t171;
    *(uint8_t*)0x7fff001fef3c = t172;
    *(uint8_t*)0x7fff001fef3b = t173;
    *(uint8_t*)0x7fff001fef3a = t174;
    *(uint8_t*)0x7fff001fef39 = t175;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t176;
    *(uint8_t*)0x7fff001fef46 = t177;
    *(uint8_t*)0x7fff001fef45 = t178;
    *(uint8_t*)0x7fff001fef44 = t179;
    *(uint8_t*)0x7fff001fef43 = t180;
    *(uint8_t*)0x7fff001fef42 = t181;
    *(uint8_t*)0x7fff001fef41 = t182;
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
    *(uint8_t*)0x7fff001fef67 = t183;
    *(uint8_t*)0x7fff001fef66 = t184;
    *(uint8_t*)0x7fff001fef65 = t185;
    *(uint8_t*)0x7fff001fef64 = t186;
    *(uint8_t*)0x7fff001fef63 = t187;
    *(uint8_t*)0x7fff001fef62 = t188;
    *(uint8_t*)0x7fff001fef61 = t189;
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
    *(uint8_t*)0x7fff001fef97 = t190;
    *(uint8_t*)0x7fff001fef96 = t191;
    *(uint8_t*)0x7fff001fef95 = t192;
    *(uint8_t*)0x7fff001fef94 = t193;
    *(uint8_t*)0x7fff001fef93 = t194;
    *(uint8_t*)0x7fff001fef92 = t195;
    *(uint8_t*)0x7fff001fef91 = t196;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t197;
    *(uint8_t*)0x7fff001fef9e = t198;
    *(uint8_t*)0x7fff001fef9d = t199;
    *(uint8_t*)0x7fff001fef9c = t200;
    *(uint8_t*)0x7fff001fef9b = t201;
    *(uint8_t*)0x7fff001fef9a = t202;
    *(uint8_t*)0x7fff001fef99 = t203;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t204;
    *(uint8_t*)0x7fff001fefb6 = t205;
    *(uint8_t*)0x7fff001fefb5 = t206;
    *(uint8_t*)0x7fff001fefb4 = t207;
    *(uint8_t*)0x7fff001fefb3 = t208;
    *(uint8_t*)0x7fff001fefb2 = t209;
    *(uint8_t*)0x7fff001fefb1 = t210;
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

    // 0x140471f71: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b6d699: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b6d6a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b6d6bc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140c35695: push rbp
    *(uint8_t*)0x7fff001fee37 = t183;
    *(uint8_t*)0x7fff001fee36 = t184;
    *(uint8_t*)0x7fff001fee35 = t185;
    *(uint8_t*)0x7fff001fee34 = t186;
    *(uint8_t*)0x7fff001fee33 = t187;
    *(uint8_t*)0x7fff001fee32 = t188;
    *(uint8_t*)0x7fff001fee31 = t189;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c356c9: cmp r10, rax
    *(bytes<0>*)<sym> = 0xae5134ce897683a2;

    // 0x140c35713: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t211;
    *(uint8_t*)0x7fff001fed6e = t212;
    *(uint8_t*)0x7fff001fed6d = t213;
    *(uint8_t*)0x7fff001fed6c = t214;
    *(uint8_t*)0x7fff001fed6b = t215;
    *(uint8_t*)0x7fff001fed6a = t216;
    *(uint8_t*)0x7fff001fed69 = t217;
    *(uint64_t*)0x7fff001fed68 = v2839;

    // 0x140c35721: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2922;

    // 0x140c35735: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xfd;
    *(uint64_t*)0x7fff001fee08 = v2857;

    // 0x140c35750: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x140c3577a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2837;

    // 0x140c357bb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5aa05f8c251898e6;

    // 0x140c357c1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3118;

    // 0x140c357d2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xe8;
    *(uint8_t*)0x7fff001fed76 = 0x99;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0x6e;
    *(uint8_t*)0x7fff001fed73 = 0xa3;
    *(uint8_t*)0x7fff001fed72 = 0xa8;
    *(uint8_t*)0x7fff001fed71 = 0x14;
    *(uint64_t*)0x7fff001fed70 = v3133;

    // 0x140c357e3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3153;

    // 0x140c3582b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3239;

    // 0x140c3586a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c35873: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x140c35886: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3180;

    // 0x140c358a2: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140c358ad: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x15;
    *(uint8_t*)0x7fff001fed65 = 0xb;
    *(uint8_t*)0x7fff001fed64 = 0xdf;
    *(uint8_t*)0x7fff001fed63 = 0xa5;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0xa6;
    *(uint64_t*)0x7fff001fed60 = v3402;

    // 0x140c358b9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t218;
    *(uint8_t*)0x7fff001fee16 = t219;
    *(uint8_t*)0x7fff001fee15 = t220;
    *(uint8_t*)0x7fff001fee14 = t221;
    *(uint8_t*)0x7fff001fee13 = t222;
    *(uint8_t*)0x7fff001fee12 = t223;
    *(uint8_t*)0x7fff001fee11 = t224;
    *(uint64_t*)0x7fff001fee10 = v3415;

    // 0x140c358c2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t225;
    *(uint8_t*)0x7fff001fed56 = t226;
    *(uint8_t*)0x7fff001fed55 = t227;
    *(uint8_t*)0x7fff001fed54 = t228;
    *(uint8_t*)0x7fff001fed53 = t229;
    *(uint8_t*)0x7fff001fed52 = t230;
    *(uint8_t*)0x7fff001fed51 = t231;
    *(uint64_t*)0x7fff001fed50 = v3428;

    // 0x140c358d1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t232;
    *(uint8_t*)0x7fff001fedd6 = t233;
    *(uint8_t*)0x7fff001fedd5 = t234;
    *(uint8_t*)0x7fff001fedd4 = t235;
    *(uint8_t*)0x7fff001fedd3 = t236;
    *(uint8_t*)0x7fff001fedd2 = t237;
    *(uint8_t*)0x7fff001fedd1 = t238;
    *(uint64_t*)0x7fff001fedd0 = v3441;

    // 0x140c358dd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3454;

    // 0x140c358ec: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t239;
    *(uint8_t*)0x7fff001fed36 = t240;
    *(uint8_t*)0x7fff001fed35 = t241;
    *(uint8_t*)0x7fff001fed34 = t242;
    *(uint8_t*)0x7fff001fed33 = t243;
    *(uint8_t*)0x7fff001fed32 = t244;
    *(uint8_t*)0x7fff001fed31 = t245;
    *(uint64_t*)0x7fff001fed30 = v3467;

    // 0x140c358fb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t246;
    *(uint8_t*)0x7fff001fed5e = t247;
    *(uint8_t*)0x7fff001fed5d = t248;
    *(uint8_t*)0x7fff001fed5c = t249;
    *(uint8_t*)0x7fff001fed5b = t250;
    *(uint8_t*)0x7fff001fed5a = t251;
    *(uint8_t*)0x7fff001fed59 = t252;
    *(uint64_t*)0x7fff001fed58 = v3480;

    // 0x140c3590a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t253;
    *(uint8_t*)0x7fff001fed96 = t254;
    *(uint8_t*)0x7fff001fed95 = t255;
    *(uint8_t*)0x7fff001fed94 = t256;
    *(uint8_t*)0x7fff001fed93 = t257;
    *(uint8_t*)0x7fff001fed92 = t258;
    *(uint8_t*)0x7fff001fed91 = t259;
    *(uint64_t*)0x7fff001fed90 = v3493;

    // 0x140c35919: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3506;

    // 0x140c35928: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3519;

    // 0x140c35937: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t260;
    *(uint8_t*)0x7fff001fed16 = t261;
    *(uint8_t*)0x7fff001fed15 = t262;
    *(uint8_t*)0x7fff001fed14 = t263;
    *(uint8_t*)0x7fff001fed13 = t264;
    *(uint8_t*)0x7fff001fed12 = t265;
    *(uint8_t*)0x7fff001fed11 = t266;
    *(uint64_t*)0x7fff001fed10 = v3532;

    // 0x140c35946: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x83;
    *(uint8_t*)0x7fff001fed2e = 0x9d;
    *(uint8_t*)0x7fff001fed2d = 0xf9;
    *(uint8_t*)0x7fff001fed2c = 0x75;
    *(uint8_t*)0x7fff001fed2b = 0xd7;
    *(uint8_t*)0x7fff001fed2a = 0x4e;
    *(uint8_t*)0x7fff001fed29 = 0x23;
    *(uint64_t*)0x7fff001fed28 = v3545;

    // 0x140c35976: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c35984: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x140c3599d: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x140c359d2: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint8_t*)0x10 = 0x0;
    *(uint32_t*)0x10 = 0x0;

    // 0x140c359f2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c359fa: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x140c35a23: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3769;

    // 0x140c35a85: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3882;

    // 0x140c35aca: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x3d;
    *(uint8_t*)0x7fff001fedde = 0xeb;
    *(uint8_t*)0x7fff001feddd = 0xca;
    *(uint8_t*)0x7fff001feddc = 0x44;
    *(uint8_t*)0x7fff001feddb = 0x10;
    *(uint8_t*)0x7fff001fedda = 0xb0;
    *(uint8_t*)0x7fff001fedd9 = 0x6e;
    *(uint64_t*)0x7fff001fedd8 = v3958;

    // 0x140c35b6a: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4150;

    // 0x140c35bb2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4229;

    // 0x140c35c4a: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4290;

    // 0x140c35c8d: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xd8;
    *(uint8_t*)0x7fff001fed3e = 0xb7;
    *(uint8_t*)0x7fff001fed3d = 0x4b;
    *(uint8_t*)0x7fff001fed3c = 0x5e;
    *(uint8_t*)0x7fff001fed3b = 0x4d;
    *(uint8_t*)0x7fff001fed3a = 0x9e;
    *(uint8_t*)0x7fff001fed39 = 0xb;
    *(uint64_t*)0x7fff001fed38 = v4495;

    // 0x140c35ce5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x26a615c2eed584a3;

    // 0x140c35d1c: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4660;

    // 0x140c35d5d: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x37;
    *(uint8_t*)0x7fff001fedbe = 0xdb;
    *(uint8_t*)0x7fff001fedbd = 0xf1;
    *(uint8_t*)0x7fff001fedbc = 0x59;
    *(uint8_t*)0x7fff001fedbb = 0x1a;
    *(uint8_t*)0x7fff001fedba = 0x60;
    *(uint8_t*)0x7fff001fedb9 = 0x10;
    *(uint64_t*)0x7fff001fedb8 = v4187;

    // 0x140c35d84: cmp r9, rcx
    *(bytes<0>*)<sym> = t267;

    // 0x140c35d8a: mov r12d, ebx
    *(bytes<0>*)<sym> = t268;

    // 0x140c35d8d: mov dword ptr [rbp - 0x80], ebx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t269;
    *(uint32_t*)0x7fff001fedb0 = t268;

    // 0x140c35dc9: cmp rbx, rcx
    *(bytes<0>*)<sym> = t270;

    // 0x140c35dd0: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t271;
    *(uint8_t*)0x7fff001fee2e = t271;

    // 0x140c35e19: cmp rbx, rcx
    *(bytes<0>*)<sym> = t272;

    // 0x140c35e20: mov r12d, r8d
    *(bytes<0>*)<sym> = t273;

    // 0x140c35e23: mov dword ptr [rbp - 0x7c], r8d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t274;
    *(uint32_t*)0x7fff001fedb4 = t273;

    // 0x140c35e6d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5075;

    // 0x140c35eea: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5228;

    // 0x140c35f02: cmp r12, rcx
    *(bytes<0>*)<sym> = t275;

    // 0x140c35f42: cmp r14, rcx
    *(bytes<0>*)<sym> = t276;

    // 0x140c35f49: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t277;
    *(uint8_t*)0x7fff001fee2f = t277;

    // 0x140c35f84: mov dword ptr [rcx + r10], r13d
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint32_t*)0x7fff001ff02c = 0x0;

    // 0x140c35f9c: cmp r14, rcx
    *(bytes<0>*)<sym> = t278;

    // 0x140c35fbf: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5429;

    // 0x140c36002: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5492;

    // 0x140c3605d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x54;
    *(uint8_t*)0x7fff001fedd6 = 0x5;
    *(uint8_t*)0x7fff001fedd5 = 0x75;
    *(uint8_t*)0x7fff001fedd4 = 0x48;
    *(uint8_t*)0x7fff001fedd3 = 0x71;
    *(uint8_t*)0x7fff001fedd2 = 0xde;
    *(uint8_t*)0x7fff001fedd1 = 0xde;
    *(uint64_t*)0x7fff001fedd0 = v5610;

    // 0x140c36068: movzx edi, r12b
    *(bytes<0>*)<sym> = t279;
    *(bytes<0>*)<sym> = t280;

    // 0x140c36079: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5650;

    // 0x140c360d5: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5762;

    // 0x140c360dc: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0xbd;
    *(uint8_t*)0x7fff001fee26 = 0xd6;
    *(uint8_t*)0x7fff001fee25 = 0x7b;
    *(uint8_t*)0x7fff001fee24 = 0x95;
    *(uint8_t*)0x7fff001fee23 = 0x17;
    *(uint8_t*)0x7fff001fee22 = 0x4d;
    *(uint8_t*)0x7fff001fee21 = 0x94;
    *(uint64_t*)0x7fff001fee20 = v5814;

    // 0x140c360f8: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5845;

    // 0x140c3612c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5931;

    // 0x140c36188: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c36190: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x140c361c7: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c361cf: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c361de: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x140c361ec: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xbd;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0x7b;
    *(uint8_t*)0x7fff001fee44 = 0x95;
    *(uint8_t*)0x7fff001fee43 = 0x17;
    *(uint8_t*)0x7fff001fee42 = 0x4d;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v6251;

    // 0x140c361f0: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5963;

    // 0x140c361f5: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
    *(uint64_t*)0x7fff001fee70 = v6041;

    // 0x140c362ea: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6549;

    // 0x140c3630d: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6604;

    // 0x140c36367: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6715;

    // 0x140c363a1: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t288;
    *(uint8_t*)0x7fff001fef46 = t289;
    *(uint8_t*)0x7fff001fef45 = t290;
    *(uint8_t*)0x7fff001fef44 = t291;
    *(uint8_t*)0x7fff001fef43 = t292;
    *(uint8_t*)0x7fff001fef42 = t293;
    *(uint8_t*)0x7fff001fef41 = t294;
    *(uint64_t*)0x7fff001fef40 = v6800;

    // 0x140c363f0: mov edx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t273;

    // 0x140c36408: mov r10d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t268;

    // 0x140c36434: movzx eax, al
    *(bytes<0>*)<sym> = t295;
    *(bytes<0>*)<sym> = t296;

    // 0x140c36452: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
    *(uint64_t*)0x7fff001fef60 = v6857;

    // 0x140c3645a: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7040;

    // 0x140c36462: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7032;

    // 0x140c364a4: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7157;

    // 0x140c364e5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7222;

    // 0x1403d4739: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1403d473e;

    // 0x1403d4746: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1403d474a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t304;
    *(uint8_t*)0x7fff001feff6 = t305;
    *(uint8_t*)0x7fff001feff5 = t306;
    *(uint8_t*)0x7fff001feff4 = t307;
    *(uint8_t*)0x7fff001feff3 = t308;
    *(uint8_t*)0x7fff001feff2 = t309;
    *(uint8_t*)0x7fff001feff1 = t310;
    *(uint64_t*)0x7fff001feff0 = v7401;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t311;
    *(uint8_t*)0x7fff001fefee = t312;
    *(uint8_t*)0x7fff001fefed = t313;
    *(uint8_t*)0x7fff001fefec = t314;
    *(uint8_t*)0x7fff001fefeb = t315;
    *(uint8_t*)0x7fff001fefea = t316;
    *(uint8_t*)0x7fff001fefe9 = t317;
    *(uint64_t*)0x7fff001fefe8 = v7409;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t318;
    *(uint8_t*)0x7fff001fefe6 = t319;
    *(uint8_t*)0x7fff001fefe5 = t320;
    *(uint8_t*)0x7fff001fefe4 = t321;
    *(uint8_t*)0x7fff001fefe3 = t322;
    *(uint8_t*)0x7fff001fefe2 = t323;
    *(uint8_t*)0x7fff001fefe1 = t324;
    *(uint64_t*)0x7fff001fefe0 = v7441;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t325;
    *(uint8_t*)0x7fff001fefde = t326;
    *(uint8_t*)0x7fff001fefdd = t327;
    *(uint8_t*)0x7fff001fefdc = t328;
    *(uint8_t*)0x7fff001fefdb = t329;
    *(uint8_t*)0x7fff001fefda = t330;
    *(uint8_t*)0x7fff001fefd9 = t331;
    *(uint64_t*)0x7fff001fefd8 = v7439;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
