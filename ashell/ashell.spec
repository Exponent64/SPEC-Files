# renovate: datasource=github-tags depName=MalpenZibo/ashell
%global release_commit b5302b1fa813e83036728fdfa782498041a8d545

Name:           ashell
Version:        0.12.1
Release:        3%{?dist}
Summary:        A ready to go status bar for Wayland compositors

License:        GPL-3.0-only
URL:            https://github.com/MalpenZibo/ashell
Source0:        %{url}/archive/%{release_commit}.tar.gz
Source1:        %{name}-vendor.tar.xz
Source2:        vendor.toml
Source3:        checksums.txt

BuildRequires:  cargo-rpm-macros
BuildRequires:  clang-devel
BuildRequires:  llvm-devel
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-server)

Requires:       libxkbcommon
Requires:       pipewire
Requires:       pipewire-pulseaudio
Requires:       wireplumber
Requires:       mesa-dri-drivers
Requires:       vulkan-loader

%description
A ready to go status bar for Wayland compositors

%prep
(cd %{_sourcedir} && sha512sum -c %{SOURCE3}) || exit 1
%autosetup -n %{name}-%{release_commit} -a1 -p1
%cargo_prep -N
cat %{SOURCE2} >> .cargo/config.toml

%build
%cargo_build

%install
install -Dpm755 target/release/%{name} %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md
%doc CHANGELOG.md
%{_bindir}/%{name}

%changelog
%autochangelog
