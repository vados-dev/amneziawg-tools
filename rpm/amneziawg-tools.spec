Name:           amneziawg-tools
Version:        3.1.20260812
Release:        r1%{?dist}
Summary:        AmneziaWG userland tools with custom naming (awgif, awgctl)

License:        MIT
URL:            https://github.com/amnezia-vpn/amneziawg-tools
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  libmnl-devel
BuildRequires:  systemd
BuildRequires:  systemd-rpm-macros

Requires:       iproute

%global _prefix /usr

# ОТКЛЮЧЕНИЕ DEBUGSOURCE/DEBUGINFO
%global debug_package %{nil}
%global _debugsource_packages %{nil}

%description
Userland tools for AmneziaWG, renamed for this deployment:
  - awgif    (upstream awg)
  - awgctl   (upstream awg-quick, replaced with custom script)

Release tag is intentionally alphabetic-prefixed (rN) so this package
always outranks the original amneziawg-tools builds.

%prep
%autosetup -n %{name}-%{version}

#%prep
#%autosetup -p1

#%build
#%make_build -C src

%build
%set_build_flags
%make_build RUNSTATEDIR=%{_rundir} -C src

%install
%make_install -C src PREFIX=%{_prefix}

%files
%license COPYING
%{_bindir}/awgif
%{_bindir}/awgctl
%{_mandir}/man8/*
%{_datadir}/bash-completion/completions/*
%{_unitdir}/awgctl@.service
%{_unitdir}/awgctl.target

%changelog
* Fri Dec 11 2026 CI Builder <ci@localhost> - r1
- Automated build from upstream sources (awgif/awgctl rename).
