Name:           amneziawg-tools
Version:        1.0.20260618
Release:        r1%{?dist}
Summary:        AmneziaWG userland tools with custom naming (awgif, awgctl)

License:        GPL-2.0
URL:            https://github.com/amnezia-vpn/amneziawg-tools
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  libmnl-devel

Requires:       iproute

%description
Userland tools for AmneziaWG, renamed for this deployment:
  - awgif    (upstream awg)
  - awgctl   (upstream awg-quick, replaced with custom script)

Release tag is intentionally alphabetic-prefixed (rN) so this package
always outranks the original amneziawg-tools builds.

%prep
%autosetup -n %{name}-%{version}

%build
%make_build -C src

%install
%make_install -C src PREFIX=%{_prefix}

%files
%license COPYING
%{_bindir}/awgif
%{_bindir}/awgctl
%{_mandir}/man8/*
%{_datadir}/bash-completion/completions/*
