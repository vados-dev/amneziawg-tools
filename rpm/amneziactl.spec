Name:           amneziactl
Version:        3.1.20261210
Release:        1%{?dist}
Summary:        AmneziaWG userspace tools (awgctl, awgcmd)
License:        MIT
URL:            https://github.com/vados-dev/amneziactl
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  systemd
BuildRequires:  systemd-rpm-macros

%global _prefix /usr

# ОТКЛЮЧЕНИЕ DEBUGSOURCE/DEBUGINFO
%global debug_package %{nil}
%global _debugsource_packages %{nil}

%description
Userspace tools for AmneziaWG VPN: awgctl (wireguard-like CLI) and
awgcmd (script to bring up tunnels). Installed under /usr
to coexist with distribution AmneziaWG/WireGuard packages.

%prep
%autosetup -p1

%build
%set_build_flags
%make_build RUNSTATEDIR=%{_rundir} -C src

%install
%make_install PREFIX=%{_prefix} BINDIR=%{_bindir} MANDIR=%{_mandir} \
    RUNSTATEDIR=%{_rundir} \
    WITH_BASHCOMPLETION=yes WITH_WGQUICK=yes WITH_SYSTEMDUNITS=yes -C src

# --- переименование в awgctl* ---
mv %{buildroot}%{_bindir}/wg          %{buildroot}%{_bindir}/awgcmd
mv %{buildroot}%{_bindir}/awgctl      %{buildroot}%{_bindir}/awgctl
mv %{buildroot}%{_mandir}/man8/awgcmd.8  %{buildroot}%{_mandir}/man8/awgcmd.8
mv %{buildroot}%{_mandir}/man8/awgctl.8  %{buildroot}%{_mandir}/man8/awgctl.8

cat > %{buildroot}%{_bindir}/awgcmd <<'EOF'
#!/bin/sh
exec /usr/bin/awgcmd "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/awgcmd

cat > %{buildroot}%{_bindir}/awgctl <<'EOF'
#!/bin/sh
exec /usr/bin/awgctl "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/awgctl

sed -E -i 's/\bawg(-quick)?\b/awgctl/g' \
    %{buildroot}%{_bindir}/awgctl \
    %{buildroot}%{_mandir}/man8/awgcmd.8 \
    %{buildroot}%{_mandir}/man8/awgctl.8

mkdir -p %{buildroot}%{_sysconfdir}/bash_completion.d
COMP_AWGCMD=""
COMP_AWGCTL=""
for d in "%{_datadir}" "/usr/share"; do
    if [ -f "%{buildroot}$d/bash-completion/completions/awgcmd" ]; then
        COMP_AWGCMD="%{buildroot}$d/bash-completion/completions/awgcmd"
    fi
    if [ -f "%{buildroot}$d/bash-completion/completions/awgctl" ]; then
        COMP_AWGCTL="%{buildroot}$d/bash-completion/completions/awgctl"
    fi
done
if [ -n "$COMP_AWGCMD" ]; then
    mv "$COMP_AWGCMD" %{buildroot}%{_sysconfdir}/bash_completion.d/awgcmd
    sed -E -i 's/\bawg(-quick)?\b/awgctl/g' \
        %{buildroot}%{_sysconfdir}/bash_completion.d/awgcmd
fi
if [ -n "$COMP_AWGCTL" ]; then
    mv "$COMP_AWGCTL" %{buildroot}%{_sysconfdir}/bash_completion.d/awgctl
    sed -E -i 's/\bawg(-quick)?\b/awgctl/g' \
        %{buildroot}%{_sysconfdir}/bash_completion.d/awgctl
fi

# systemd-юниты: переименовать и перепрошить пути под /usr/local
mv %{buildroot}%{_unitdir}/awgctl@.service %{buildroot}%{_unitdir}/awgctl@.service
mv %{buildroot}%{_unitdir}/awgctl.target   %{buildroot}%{_unitdir}/awgctl.target
sed -E -i -e 's|/usr/bin/|/usr/local/bin/|g' \
          -e 's/\bawg(-quick)?\b/awgctl/g' \
    %{buildroot}%{_unitdir}/awgctl@.service \
    %{buildroot}%{_unitdir}/awgctl.target

mkdir -p %{buildroot}%{_sysconfdir}/amnezia/amneziawg

%files
%doc README.md
%license COPYING
%{_bindir}/awgcmd
%{_bindir}/awgctl
%dir %{_sysconfdir}/amnezia/amneziawg
%{_sysconfdir}/bash_completion.d/awgcmd
%{_sysconfdir}/bash_completion.d/awgctl
%{_unitdir}/awgctl@.service
%{_unitdir}/awgctl.target
%{_mandir}/man8/awgcmd.8*
%{_mandir}/man8/awgctl.8*

%changelog
* Thu Dec 10 2026 local build <local@localhost> - 3.1.20261210
- Initial RPM packaging of amneziactl (awgcmd, awgctl)
