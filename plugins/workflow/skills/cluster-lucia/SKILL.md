---
name: cluster-lucia
description: "Use as soon as you work on Lucia, the CÉCI Tier-1 supercomputer of Cenaero (Wallonia) where my NEMO-BAMHBI runs and the CDOM and CEM projects live (hostname frontal01 or frontal02, compute nodes cna, cni, cns, cnl), before any Slurm job, choice of account or partition, BUh credit check, data transfer, storage or scratch operation, or install. Gives the rules so that jobs run and nothing gets lost."
---

```text
     ┌───────┐
     │ ◉   ◉ │       C   L   A   U   D   E
     │   ▿   │
     └─┬───┬─┘       Lucia cluster (Cenaero, Wallonia): access, GPUs,
     ┌─┴───┴─┐       Slurm, billing, storage and software environment.
     │ ▓▓▓▓▓ │
     └─┘   └─┘
```

# CLUSTER LUCIA (CENAERO)

How Lucia works, so that my NEMO-BAMHBI jobs run and nothing gets lost. From the [Lucia docs](https://doc.lucia.cenaero.be),
the [CÉCI](https://www.ceci-hpc.be) pages (marked (CÉCI)), first written by Victor Mangeleer for his `VikVador/Claude`
skills and adapted to my work. [verify] = missing or ambiguous.

**Last checked: 2026-11-01** (29 pages of the docs on 2026-10-27; the cluster on 2026-10-28 from `frontal02`, with
`sinfo`, `sacctmgr`, `scontrol`, `mmlsquota`, `sbatch --test-only`, no job run).

> **Keep this file up to date.** If the date above is more than one month old, before relying on this file:
> 1. launch **an agent with the model `sonnet`** to re-read the [Lucia docs](https://doc.lucia.cenaero.be) and the
>    [CÉCI pages](https://www.ceci-hpc.be/clusters/lucia/), and to list every value that differs from this file;
> 2. check your memory for anything useful learned on Lucia since then;
> 3. propose the changes to me; after my yes, make them in a clone of verezem/Claude and push, never in
>    `~/.claude/plugins/`.

| File                           | Use      | When                              |
| ------------------------------ | -------- | --------------------------------- |
| `references/access.md`         | **Read** | only when setting up access (§ 1) |
| `references/cpu-partitions.md` | **Read** | before any NEMO (CPU) job (§ 4)   |
| `references/modules.md`        | **Read** | only for modules, CUDA, MPI       |
| `references/remote-session.md` | **Read** | only for a remote session (§ 10)  |

Related: the `cluster-remote` skill for a remote Claude session.

**Contents**

0. In short
1. Access
2. Hardware
3. Our resources
4. Slurm
5. Billing
6. Storage
7. Data and transfers
8. Software environment
9. Job template
10. Misc
11. Open questions

---

## 0. IN SHORT

1. **`--account=bsmfc` and `--partition=<name>`** in every job (the MAST project, shared with the whole group).
2. **CDOM and CEM live in scratch** (`/gpfs/scratch/acad/bsmfc/pverezem/`): scratch is **wiped at the May and November
   maintenances**, without backup. Code goes to GitHub (`verezem/CDOM`, `verezem/CEM`), results worth keeping to the
   project space; if the next wipe is less than 15 days away, warn me before writing to scratch (§ 6).
3. **No wall-time extension**: NEMO runs restart from their restart files (§ 4).
4. **Every job costs credits** (BUh) from the group's pool: a full `batch` node costs 128 BUh/h; a project out of
   credits cannot submit (§ 5).
5. **Files in projects and scratch must belong to the project group**, otherwise "Disk quota exceeded" (§ 6).
6. **No computation on login nodes**; login through an SSH gateway (`gwceci.uliege.be`, ULiège VPN off campus).
7. **Installs**: ask me first, every time. Containers: Apptainer only; software through Lmod / EasyBuild modules (§ 8).
8. Before submitting, go through the checklist of § 9.

---

## 1. ACCESS

| Item     | Details                                                                                        |
| -------- | ---------------------------------------------------------------------------------------------- |
| Login    | `frontal.lucia.cenaero.be`, round robin over `frontal01` / `frontal02`, through an SSH gateway |
| Gateway  | ULiège: `gwceci.uliege.be`, ULiège VPN off campus (CÉCI)                                       |
| Password | valid 365 days, expired = no login even with a key: `passwd_days_left`                         |
| Support  | https://support.lucia.cenaero.be (Redmine, HPC credentials), or it@cenaero.be                  |

- Login nodes: light tasks and small compilations only. Each has 128 cores and 251 GB, shared by every user, with no
  per-user memory or CPU cap (cgroup and `ulimit` unlimited, 2026-10-28): keep it light (`nice`, 4 threads).
- A reconnection can land on the other login node: tmux sessions and processes started there keep running
  (`ssh frontal01` from Lucia to reach them).
- Support tickets: give job IDs, project, paths and error messages. Web access (Open OnDemand): `references/access.md`.

---

## 2. HARDWARE

AMD EPYC Milan (no hyperthreading), HDR InfiniBand fat tree, 10 Gb/s to Belnet. RHEL 8, Slurm 25.11.6. ~4 PFLOPS.

| Type           | Nodes (`sinfo`)      | GPUs / node            | CPUs | RAM / node (usable) |
| -------------- | -------------------- | ---------------------- | ---: | ------------------- |
| GPU            | `cna[001-050]` (50)  | **4× A100 40 GB**      |   32 | 256 GB (240 GB)     |
| AI             | `cni[001-002]` (2)   | **8× A100 SXM4 80 GB** |   64 | 2 TB (2000 GB)      |
| Visualization  | `cng[001-004]` (4)   | 4× T4 16 GB            |   32 | 512 GB (492 GB)     |
| Large / XLarge | `cnl`, `cnx` (7 + 1) | –                      |   64 | 2 TB / 4 TB         |

- No local disk, except 6.4 TB NVMe on the AI nodes.
- 200 A100 40 GB: `cna[001-048]` in `gpu`, `cna[049-050]` in `debug-gpu`. GRES: `gpu:A100:4` (`cna`), `gpu:A100:8`
  (`cni`), `gpu:T4:4` (`cng`). NVLink between the GPUs of a node: not documented [verify].

---

## 3. OUR RESOURCES

| What            | Value                                                                                         |
| --------------- | --------------------------------------------------------------------------------------------- |
| Slurm account   | `bsmfc` (MAST group, Marilaure Grégoire), shared with the group                                |
| Project space   | `/gpfs/projects/acad/bsmfc/` (long term, backed up)                                            |
| My scratch      | `/gpfs/scratch/acad/bsmfc/pverezem/` (group `bsmfc`): `CDOM/`, `CEM/`                          |
| Partitions used | CPU partitions for NEMO (`references/cpu-partitions.md`); `large` for big-memory analysis      |
| Environment     | modules for NEMO builds (`references/modules.md`); my Python environment for analysis [verify] |

Credits of `bsmfc` on 2026-10-28 (`get_slurm_quota`, measured by Victor): 31 443 476 of 40 000 000 BUh used, 8.6 M
left (21 %), expires 2027-09-21. The pool is the whole group's: check `get_slurm_quota` before a long ensemble.

---

## 4. SLURM

- **`--account` and `--partition`** in every job, as in all the examples of the docs.
- **At most 8 CPUs and 60 GB per GPU** on `gpu`: a full node = `--gpus=4 --cpus-per-task=8 --mem=240G`.
- **No wall-time extension**: restart from restart files (NEMO) or checkpoints.
- GPU syntax: `--gpus=N` (docs) or `--gres=gpu:N`, both accepted (`--test-only`).

**My NEMO-BAMHBI jobs run on the CPU partitions: read `references/cpu-partitions.md` before any job.** Below, the
GPU and big-memory partitions. Live values:
`sacctmgr show qos format=Name,MaxTRESPU%16,MaxJobsPU,MaxSubmitPU,MaxTRES%32,MaxWall`.

| Partition         | Nodes               | Max wall    | Limits                                     | Use            |
| ----------------- | ------------------- | ----------- | ------------------------------------------ | -------------- |
| `gpu`             | 48 × 4 A100 40 GB   | **48 h**    | **48 GPUs**, 12 nodes per user             | trainings      |
| `ia`              | 2 × 8 A100 80 GB    | **48 h**    | –                                          | big models     |
| `debug-gpu`       | 2 × 4 A100 40 GB    | **2 h**     | 2 nodes/job, 1 running, 10 queued per user | tests          |
| `visu`            | 4 × 4 T4            | 4 h         | exactly 1 GPU, ≤ 8 CPUs, ≤ 123 GB, 1 job   | light GPU work |
| `large`, `xlarge` | 7 × 2 TB / 1 × 4 TB | 168 / 336 h | ≥ 490 / 1000 GB per job, 4 / 1 nodes/user  | big memory     |

- **No preemption**: `PreemptMode=OFF` on `gpu`, `ia`, `debug-gpu` and `batch` (2026-10-28). Cancellation of
  underused GPUs and requeue: not documented, nothing seen in the configuration [verify]. Partitions do not overlap.
- GPU nodes are shared between jobs (`ExclusiveUser=NO`, `OverSubscribe=NO`): a 1-GPU job gets 8 CPUs of a node
  (`--test-only`). Default memory: 7.5 GB per CPU on `gpu` / `debug-gpu` (= 60 GB per GPU), 31 GB on `ia`.
- `xlarge`: the partition says 7 days, but its QoS overrides it with 14 days (`PartitionTimeLimit`).
- Interactive: `srun -p debug-gpu -A bsmfc --gpus=1 -t 60 --pty bash`.
- Arrays: `#SBATCH --array=0-19`, output `%A-%a_%x.out`, `$SLURM_ARRAY_TASK_ID`.

---

## 5. BILLING

In BUh: the largest of requested CPUs, memory and GPUs (in CPU equivalents) × weight of the node × hours. Weights
from `scontrol show partition`, per CPU / GB of memory / GPU:

| Partition     | Weights             |       1 GPU |        Full node |
| ------------- | ------------------- | ----------: | ---------------: |
| `gpu`         | 16 / 2.13 / 128     |   128 BUh/h |    **512 BUh/h** |
| `ia`          | 25.6 / 0.82 / 204.8 | 204.8 BUh/h | **1638.4 BUh/h** |
| `visu`        | 4 per CPU           |    32 BUh/h |        128 BUh/h |
| `batch` (CPU) | 1 per CPU           |           – |        128 BUh/h |

- **A project out of credits, or expired, cannot submit.** Top-up:
  https://login.ceci-hpc.be/init-project/#update_project.
- Usage: `get_slurm_quota`, or
  `sreport cluster AccountUtilizationByUser Accounts=bsmfc -t Hour -T billing Start=... End=...`.
- Fair share: 85 % for non-economic projects (70 % universities), shared equally between the projects of a category.

---

## 6. STORAGE

IBM Spectrum Scale (GPFS), about 3 PiB. Default quotas in space / files.

| Path                                | Default quota  | Backup                         | Use                          |
| ----------------------------------- | -------------- | ------------------------------ | ---------------------------- |
| `/gpfs/home/<org>/<user>` (`$HOME`) | 200 GB / ~1 M  | snapshots 7 days, tape 30 days | code, configs                |
| `/gpfs/projects/<org>/<project>`    | 1000 GB / ~1 M | snapshots 7 days, tape 30 days | shared data, long term       |
| `/gpfs/scratch/<org>/<project>`     | 1000 GB / ~1 M | **none**, wiped (below)        | fast I/O (NVMe burst buffer) |

The group's on 2026-10-28 (`mmlsquota`, soft quota / hard limit):

| Space                    | Used     | Space quota / limit | Files used | Files quota  |
| ------------------------ | -------- | ------------------- | ---------- | ------------ |
| projects `bsmfc` (group) | 99.6 TB  | 150 / 195 TB        | 1.9 M      | 10.2 M       |
| scratch `bsmfc` (group)  | 121.5 TB | 150 / 195 TB        | 2.1 M      | 10.2 M       |

- **Scratch purge**: at the May and November maintenances (next **2026-11-30**, § 10), announced 15 days before.
  If the next maintenance is less than 15 days away, warn me before writing to scratch.
- **My home**: check it with `mmlsquota -u pverezem --block-size g ess:home` before installing environments or
  `node_modules`; the file count fills before the space. The default quotas of the docs (and CÉCI's 50 / 50 / 100 GB)
  do not apply to `bsmfc`.
- **CDOM and CEM are in scratch**: before each May and November maintenance, every change is pushed to GitHub and
  the results to keep are copied to the project space (with `rsync`, as below).
- Check: `mmlsquota -g <project> --block-size g ess:projects` (or `ess:scratch`, `ess:home` with `-u <user>`).
- **Group trap**: files in projects and scratch must belong to the project group, otherwise "Disk quota exceeded".
  Use `newgrp <project>`, copy with `rsync -av --no-p --no-g --chmod=ug=rwX` or `cp` (not `mv`, not `scp`).
- Snapshots: `~/.snapshots/` (restore with `cp -p`); tape restores through a ticket.

---

## 7. DATA AND TRANSFERS

- I/O-heavy work goes to scratch (burst buffer, ~15× faster than projects); copy results elsewhere afterwards.
- Avoid millions of small files (file quotas). Only the AI nodes have a local disk (§ 2).
- Transfers: `rsync` / `scp` through the SSH gateway. No DTN, no Globus documented [verify].
- Internet: yes from the login nodes (GitHub, PyPI, `api.wandb.ai`, `claude.ai` reached on 2026-10-28;
  `apptainer pull docker://...` works there); from compute nodes [verify].

---

## 8. SOFTWARE ENVIRONMENT

- **Installs**: any install or upgrade, in an environment or in my home, ask me first.
- The [cybersecurity page](https://doc.lucia.cenaero.be/cyber/) asks to install nothing from unverified sources and
  to use only the modules and environments of the module managers: install only official releases (checksum
  verified). No documented policy for conda, pip or PyTorch [verify].
- Software through Lmod and EasyBuild modules (stacks, CUDA, Python, MPI, own builds: `references/modules.md`).
- Containers: Apptainer only (`ml containers/apptainer`), GPUs with `--nv`. Set `APPTAINER_CACHEDIR` to the project
  scratch (the default `~/.apptainer` grows large).

---

## 9. JOB TEMPLATE

- **NEMO-BAMHBI jobs**: reuse the job script already in the project folder (CDOM, CEM); never write a new one from
  scratch without asking me. CPU partitions and their limits: `references/cpu-partitions.md`.

Before a job:

- [ ] `--account=bsmfc` and the right `--partition` (§ 3, § 4)?
- [ ] `get_slurm_quota`: enough credits left in the group's pool (§ 5)?
- [ ] Can it run longer than the partition's wall time: does it write restart files and chain?
- [ ] Do the output files in projects or scratch belong to the project group (§ 6)?
- [ ] Scratch: is the next maintenance more than 15 days away, or did you warn me (§ 6)?

---

## 10. MISC

- **Acknowledgement** (required): *"The present research benefited from computational resources made available on
  Lucia, the Tier-1 supercomputer of the Walloon Region, infrastructure funded by the Walloon Region under the grant
  agreement n°1910247."*
- **Maintenance**: quarterly, Mondays 07:00–19:00. Next **Monday 2026-11-30** (scratch wiped; banner of the docs on
  2026-10-28), then planned 2027-02-22, 2027-05-10, 2027-09-13, 2027-11-29 [verify].
- Lucia is mainly meant for large jobs; short wall times favour the rotation of the jobs.
- Security: never share credentials or keys, report a lost key to support at once; Lucia is not a backup system.
- Remote Claude session: `references/remote-session.md`.

---

## 11. OPEN QUESTIONS

| #   | Question                                                | Status                          |
| --- | ------------------------------------------------------- | ------------------------------- |
| 1   | Internet from compute nodes?                            | **open**, test from a job       |
| 2   | Policy for conda / pip?                                 | **open**, ask support (§ 8)     |
| 3   | Long, light processes on login nodes (tmux, Claude)?    | **open**, ask support           |
| 4   | Is `node` available (module) for the slide template?    | **open**, `module spider nodejs` |
| 5   | Maintenance dates of 2027?                              | **open**, docs banner (§ 10)    |
